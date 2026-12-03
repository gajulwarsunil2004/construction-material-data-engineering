
# Construction Material Data Engineering Pipeline

An end-to-end batch data engineering project that processes construction material inventory data using Python, PostgreSQL, and SQL.

The pipeline ingests raw CSV data, validates and cleans records, stores valid records in a production table, and separates invalid records for review.

## Project Overview

Construction companies manage materials such as cement, steel, sand, bricks, and concrete. Incorrect inventory data can affect stock planning and reporting.

This project demonstrates how to build an automated data pipeline to process construction material records reliably.

### Project Objectives

- Extract material inventory data from CSV files.
- Load raw records into PostgreSQL staging tables.
- Validate and clean incoming records.
- Store valid records in a production table.
- Separate invalid records into a rejected records table.
- Automate pipeline execution.
- Maintain execution logs.
- Perform automated testing.

## Technology Stack

| Technology      | Purpose                           |
| --------------- | --------------------------------- |
| Python          | Data ingestion and transformation |
| PostgreSQL      | Database storage                  |
| SQL             | Data querying and management      |
| Psycopg 3       | Python-PostgreSQL connection      |
| Pandas          | Supporting data processing        |
| Python unittest | Automated testing                 |
| Git             | Version control                   |
| GitHub          | Project hosting                   |

## Pipeline Architecture

```text
             Raw CSV Dataset
                    |
                    v
             Data Ingestion
                    |
                    v
          PostgreSQL Staging Table
                    |
                    v
            Data Validation
                    |
              +-----+-----+
              |           |
              v           v
        Valid Records  Invalid Records
              |           |
              v           v
       Production Table  Rejected Table
              |
              v
        Automated Testing
              |
              v
         Execution Logs
```

## Project Structure

```text
construction-data-engineering/
│
├── data/
│   ├── raw/
│   │   └── materials.csv
│   └── processed/
│       ├── processed_materials.csv
│       └── rejected_materials.csv
│
├── ingestion/
│   ├── connect_postgres.py
│   ├── ingest_materials.py
│   └── process_materials.py
│
├── transformation/
│   └── clean_materials.py
│
├── test/
│   ├── test_materials.py
│   └── test_pipeline.py
│
├── logs/
│
├── .env
├── .gitignore
├── README.md
├── run_pipeline.py
├── POSTegres.sql
├── construction.sql
├── material_cost.py
├── read_data.py
└── sql_practice_queries.sql
```

## Pipeline Workflow

### 1. Data Ingestion

- Reads construction material records from a CSV file.
- Checks required CSV columns.
- Loads records into the PostgreSQL staging table.

### 2. Data Transformation

- Reads records from the staging table.
- Checks for missing material information.
- Validates numeric values.
- Identifies invalid records.

### 3. Data Storage

Valid records are stored in:

`materials_clean`

Invalid records are stored in:

`rejected_materials`

Raw ingested records are stored in:

`staging_materials`

### 4. Automated Testing

The test suite verifies:

- Staging record count.
- Valid production record count.
- Rejected record handling.
- Invalid records are not inserted into production.

### 5. Pipeline Orchestration

The `run_pipeline.py` program executes ingestion, transformation, and automated tests sequentially.

## Sample Dataset

The raw CSV contains these columns:

| Column        | Description                |
| ------------- | -------------------------- |
| material_id   | Unique material identifier |
| material_name | Construction material name |
| quantity      | Available quantity         |
| price         | Material price             |
| supplier      | Supplier name              |

The learning dataset currently contains 12 records:

- 10 valid records.
- 2 intentionally invalid records.

## Installation and Setup

### Prerequisites

- Python 3
- PostgreSQL
- Git
- Visual Studio Code (recommended)

### 1. Clone the repository

```bash
git clone https://github.com/gajulwarsunil2004/construction-material-data-engineering.git
```

```bash
cd construction-material-data-engineering
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on macOS:

```bash
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
python -m pip install "psycopg[binary]" python-dotenv pandas
```

### 4. Configure environment variables

Create a `.env` file in the project root.

Add your own local PostgreSQL credentials:

```env
DB_HOST=127.0.0.1
DB_PORT=5432
DB_NAME=construction_db
DB_USER=your_postgres_username
DB_PASSWORD=your_local_password
```

Never upload your `.env` file or database password to GitHub.

### 5. Create the PostgreSQL database and tables

Create the database and required tables using your PostgreSQL tools and the SQL scripts provided in the repository.

Ensure the required staging, production, and rejected-record tables exist before running the pipeline.

### 6. Run the complete pipeline

```bash
python run_pipeline.py
```

## Run Automated Tests

```bash
python -m unittest discover -s test -p "test_pipeline.py" -v
```

## Current Test Results

The pipeline has successfully passed four automated tests.

| Test                                         | Result |
| -------------------------------------------- | ------ |
| Staging contains 12 records                  | PASS   |
| Production contains 10 valid records         | PASS   |
| Invalid records are rejected                 | PASS   |
| Invalid records are excluded from production | PASS   |

## Current Project Status

**Completed:**

- CSV data ingestion.
- PostgreSQL database integration.
- Data validation and cleaning.
- Rejected record handling.
- Master pipeline execution.
- Logging.
- Automated testing.
- Git and GitHub integration.

**Future improvements:**

- Docker containerization.
- Apache Airflow orchestration.
- Cloud deployment.
- Data quality monitoring.
- Advanced pipeline monitoring.
- Production deployment and automation.

This is currently a locally executed educational batch pipeline. Cloud deployment and productionization are planned enhancements.

## Author

**Gajulwar Sunil**

GitHub: https://github.com/gajulwarsunil2004

Project: [Construction Material Data Engineering Pipeline](https://github.com/gajulwarsunil2004/construction-material-data-engineering)

---

*This project is developed as a practical learning project to understand real-world data engineering concepts and workflows.*
