
import os
import logging
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# 1. Find project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# 2. Load database credentials
load_dotenv(PROJECT_ROOT / ".env")

# 3. Create logs folder
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# 4. Configure logging
logging.basicConfig(
    filename=LOG_DIR / "pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

connection = None

try:
    logging.info("Data cleaning pipeline started")

    # 5. Connect to PostgreSQL
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    logging.info("PostgreSQL connection successful")

    with connection.cursor() as cursor:

        # 6. Read records from staging table
        cursor.execute("""
            SELECT
                material_id,
                material_name,
                quantity,
                price,
                supplier
            FROM staging_materials
        """)

        records = cursor.fetchall()

        valid_records = []
        rejected_records = []

        # 7. Validate every record
        for row in records:

            material_id, material_name, quantity, price, supplier = row

            reasons = []

            if material_id is None or not material_id.strip():
                reasons.append("Missing material ID")

            if material_name is None or not material_name.strip():
                reasons.append("Missing material name")

            if supplier is None or not supplier.strip():
                reasons.append("Missing supplier")

            if quantity is None:
                reasons.append("Missing quantity")
            elif quantity < 0:
                reasons.append("Negative quantity")

            if price is None:
                reasons.append("Missing price")
            elif price < 0:
                reasons.append("Negative price")

            if reasons:
                rejected_records.append(
                    (row, "; ".join(reasons))
                )

            else:
                valid_records.append((
                    material_id.strip(),
                    material_name.strip(),
                    quantity,
                    price,
                    supplier.strip()
                ))

        # 8. Insert valid records into production table
        inserted_count = 0

        for record in valid_records:

            cursor.execute("""
                INSERT INTO materials_clean (
                    material_id,
                    material_name,
                    quantity,
                    price,
                    supplier
                )
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT (material_id) DO NOTHING
            """, record)

            inserted_count += cursor.rowcount

        # 9. Clear rejected records from previous run
        cursor.execute(
            "TRUNCATE TABLE rejected_materials"
        )

        # 10. Insert rejected records from current run
        for row, reason in rejected_records:

            cursor.execute("""
                INSERT INTO rejected_materials (
                    material_id,
                    material_name,
                    quantity,
                    price,
                    supplier,
                    rejection_reason
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (*row, reason))

    # 11. Save database changes
    connection.commit()

    # 12. Display pipeline summary
    print("Data cleaning pipeline completed successfully!")
    print("Total records read:", len(records))
    print("Valid records:", len(valid_records))
    print("Rejected records:", len(rejected_records))
    print("New records inserted:", inserted_count)

    # 13. Save execution details in log file
    logging.info("Total records read: %s", len(records))
    logging.info("Valid records: %s", len(valid_records))
    logging.info("Rejected records: %s", len(rejected_records))
    logging.info("New records inserted: %s", inserted_count)
    logging.info("Data cleaning pipeline completed successfully")

except Exception:
    if connection is not None:
        connection.rollback()

    logging.exception("Data cleaning pipeline failed")
    raise

finally:
    if connection is not None:
        connection.close()
        logging.info("Database connection closed")
