
import csv
import logging
from pathlib import Path


# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

input_file = BASE_DIR / "data" / "raw" / "materials.csv"

valid_file = BASE_DIR / "data" / "processed" / "processed_materials.csv"

invalid_file = BASE_DIR / "data" / "processed" / "rejected_materials.csv"

log_file = BASE_DIR / "data" / "processed" / "pipeline.log"


# =====================================
# 2. CREATE OUTPUT FOLDER
# =====================================

valid_file.parent.mkdir(parents=True, exist_ok=True)


# =====================================
# 3. CONFIGURE LOGGING
# =====================================

logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


# =====================================
# 4. CALCULATE MATERIAL COST
# =====================================

def calculate_cost(quantity, price):
    return quantity * price


# =====================================
# 5. VALIDATE MATERIAL DATA
# =====================================

def validate_material(quantity, price):

    if quantity <= 0:
        return False

    if price <= 0:
        return False

    return True


# =====================================
# 6. PROCESS MATERIAL DATA
# =====================================

def process_materials():

    logging.info("Data pipeline started")

    valid_records = []
    invalid_records = []

    total_inventory_value = 0

    try:

        # Read raw CSV file
        with open(input_file, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            required_columns = {
                "material_id",
                "material_name",
                "quantity",
                "price",
                "supplier"
            }

            if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                raise ValueError("CSV is missing required columns")

            for row in reader:

                try:

                    material_name = row["material_name"]
                    quantity = int(row["quantity"])
                    price = float(row["price"])

                    if validate_material(quantity, price):

                        total_cost = calculate_cost(quantity, price)

                        row["total_cost"] = total_cost

                        valid_records.append(row)

                        total_inventory_value += total_cost

                    else:

                        row["reason"] = "Invalid quantity or price"

                        invalid_records.append(row)

                        logging.warning(
                            "Invalid material record: %s",
                            material_name
                        )

                except (ValueError, TypeError) as error:

                    row["reason"] = f"Invalid data: {error}"

                    invalid_records.append(row)

                    logging.warning(
                        "Could not process row %s: %s",
                        row.get("material_id", "Unknown"),
                        error
                    )

        # Save valid records
        with open(valid_file, "w", newline="", encoding="utf-8") as file:

            fieldnames = [
                "material_id",
                "material_name",
                "quantity",
                "price",
                "supplier",
                "total_cost"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(valid_records)

        # Save invalid records
        with open(invalid_file, "w", newline="", encoding="utf-8") as file:

            fieldnames = [
                "material_id",
                "material_name",
                "quantity",
                "price",
                "supplier",
                "reason"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()
            writer.writerows(invalid_records)

        logging.info("Valid records: %d", len(valid_records))
        logging.info("Invalid records: %d", len(invalid_records))
        logging.info("Total inventory value: %.2f", total_inventory_value)

        logging.info("Data pipeline completed successfully")

        print("\n========== DATA PIPELINE REPORT ==========")
        print("Valid Records:", len(valid_records))
        print("Invalid Records:", len(invalid_records))
        print("Total Inventory Value:", total_inventory_value)
        print("Pipeline completed successfully!")
        print("==========================================")

    except (FileNotFoundError, ValueError, OSError):
        logging.exception("Data pipeline failed")
        print("Pipeline failed. Check the log file for details.")


# =====================================
# 7. RUN THE PIPELINE
# =====================================

if __name__ == "__main__":
    process_materials()
