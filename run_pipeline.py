
import subprocess
import sys
import logging
from pathlib import Path

# Find project directory
PROJECT_ROOT = Path(__file__).resolve().parent

# Create logs folder
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_DIR / "master_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_step(step_name, command):

    print("\n" + "=" * 50)
    print("STARTING:", step_name)
    print("=" * 50)

    logging.info("Starting: %s", step_name)

    try:
        subprocess.run(
            command,
            cwd=PROJECT_ROOT,
            check=True
        )

        print(step_name, "completed successfully!")

        logging.info("Completed: %s", step_name)

    except subprocess.CalledProcessError as error:

        print(step_name, "FAILED!")

        logging.exception(
            "Failed: %s", step_name
        )

        raise error


def main():

    print("\nCONSTRUCTION MATERIAL DATA PIPELINE")
    print("Starting complete pipeline...")

    try:

        # Step 1: Data ingestion
        run_step(
            "DATA INGESTION",
            [
                sys.executable,
                "ingestion/ingest_materials.py"
            ]
        )

        # Step 2: Data cleaning
        run_step(
            "DATA CLEANING",
            [
                sys.executable,
                "transformation/clean_materials.py"
            ]
        )

        # Step 3: Automated testing
        run_step(
            "AUTOMATED TESTING",
            [
                sys.executable,
                "-m",
                "unittest",
                "discover",
                "-s",
                "test",
                "-p",
                "test_pipeline.py",
                "-v"
            ]
        )

        print("\n" + "=" * 50)
        print("ALL PIPELINE STEPS COMPLETED SUCCESSFULLY!")
        print("=" * 50)

        logging.info("Master pipeline completed successfully")

    except subprocess.CalledProcessError:

        print("\nPIPELINE FAILED. Check the error above.")

        logging.error("Master pipeline failed")

        sys.exit(1)


if __name__ == "__main__":
    main()
