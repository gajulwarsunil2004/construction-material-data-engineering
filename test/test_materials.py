import os
import unittest

import psycopg
from dotenv import load_dotenv

load_dotenv()


class TestMaterialsData(unittest.TestCase):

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

    def test_total_records(self):
        with self.connection.cursor() as cursor:
            cursor.execute(
                "SELECT COUNT(*) FROM materials_clean"
            )
            count = cursor.fetchone()[0]

        self.assertEqual(count, 10)

    def test_duplicate_material_ids(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT material_id
                FROM materials_clean
                GROUP BY material_id
                HAVING COUNT(*) > 1
            """)
            duplicates = cursor.fetchall()

        self.assertEqual(duplicates, [])

    def test_missing_values(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM materials_clean
                WHERE material_id IS NULL
                   OR material_name IS NULL
                   OR supplier IS NULL
            """)
            count = cursor.fetchone()[0]

        self.assertEqual(count, 0)

    def test_negative_values(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT COUNT(*)
                FROM materials_clean
                WHERE quantity < 0 OR price < 0
            """)
            count = cursor.fetchone()[0]

        self.assertEqual(count, 0)


if __name__ == "__main__":
    unittest.main()