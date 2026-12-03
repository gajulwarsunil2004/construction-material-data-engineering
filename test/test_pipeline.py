
import os
import unittest
from pathlib import Path

import psycopg
from dotenv import load_dotenv

# Load database configuration
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")


class TestConstructionPipeline(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.connection = psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )

    @classmethod
    def tearDownClass(cls):
        cls.connection.close()

    def test_staging_has_12_records(self):
        with self.connection.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) FROM staging_materials"
            )
            count = cursor.fetchone()[0]

        self.assertEqual(count, 12)

    def test_production_has_10_valid_records(self):
        with self.connection.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) FROM materials_clean"
            )
            count = cursor.fetchone()[0]

        self.assertEqual(count, 10)

    def test_invalid_records_are_rejected(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(DISTINCT material_id)
                FROM rejected_materials
                WHERE material_id IN ('M011', 'M012')
            """)
            count = cursor.fetchone()[0]

        self.assertEqual(count, 2)

    def test_invalid_records_not_in_production(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM materials_clean
                WHERE material_id IN ('M011', 'M012')
            """)
            count = cursor.fetchone()[0]

        self.assertEqual(count, 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
