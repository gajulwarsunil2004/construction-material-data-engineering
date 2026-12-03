
import os
import csv
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# 1. Find project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 2. Load database credentials
load_dotenv(PROJECT_ROOT / ".env")

# 3. Find CSV file
CSV_FILE = PROJECT_ROOT / "data" / "raw" / "materials.csv"

# 4. Required CSV columns
required_columns = [
    "material_id",
    "material_name",
    "quantity",
    "price",
    "supplier"
]

records = []

# 5. Read all CSV records
with CSV_FILE.open("r", newline="", encoding="utf-8-sig") as file:

    reader = csv.DictReader(file)

    if reader.fieldnames is None:
        raise ValueError("CSV file is empty")

    if not set(required_columns).issubset(reader.fieldnames):
        raise ValueError(
            f"Incorrect CSV columns: {reader.fieldnames}"
        )

    for row_number, row in enumerate(reader, start=2):

        try:
            material_id = (row["material_id"] or "").strip()
            material_name = (row["material_name"] or "").strip()
            supplier = (row["supplier"] or "").strip()

            quantity_text = (row["quantity"] or "").strip()
            price_text = (row["price"] or "").strip()

            quantity = int(quantity_text) if quantity_text else None
            price = float(price_text) if price_text else None

            records.append((
                material_id,
                material_name,
                quantity,
                price,
                supplier
            ))

        except (ValueError, AttributeError) as error:
            raise ValueError(
                f"Invalid number at CSV row {row_number}: {error}"
            ) from error

# 6. Connect to PostgreSQL and load staging table
try:
    with psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    ) as connection:

        with connection.cursor() as cursor:

            # Clear previous staging records
            cursor.execute(
                "TRUNCATE TABLE staging_materials"
            )

            # Insert all CSV records
            cursor.executemany(
                """
                INSERT INTO staging_materials (
                    material_id,
                    material_name,
                    quantity,
                    price,
                    supplier
                )
                VALUES (%s, %s, %s, %s, %s)
                """,
                records
            )

    print("Data ingestion successful!")
    print("Records loaded:", len(records))

except Exception as error:
    print("Data ingestion failed:", error)
    raise
