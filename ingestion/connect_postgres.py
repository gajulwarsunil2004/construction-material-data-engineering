import os
import psycopg
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

# Connect to PostgreSQL
try:
    connection = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    print("PostgreSQL connection successful!")

    # Read material records
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM materials LIMIT 5")

        records = cursor.fetchall()

        for record in records:
            print(record)

    connection.close()

except Exception as error:
    print("Database connection failed:", error)