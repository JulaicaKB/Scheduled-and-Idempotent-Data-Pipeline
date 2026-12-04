# Task 03 – Scheduled and Idempotent Data Pipeline

## Overview
This project implements an incremental data pipeline using Python, Pandas and MySQL.

The pipeline reads sales data from Excel files, identifies records that do not already exist in the destination database, and inserts only new records.

## Features
- Incremental data loading
- Idempotent execution
- Duplicate order ID validation
- MySQL database integration
- Execution logging
- Success and failure tracking
- Scheduling support through Windows Task Scheduler

## Technologies Used
- Python
- Pandas
- MySQL
- mysql-connector-python
- python-dotenv
- openpyxl
- Windows Task Scheduler

## Project Structure
```text
Task_3/
├── main.py
├── newrec.py
├── newrec2.py
├── requirements.txt
├── .gitignore
├── .env                        #Local only; not uploaded to GitHub
├── data/
│   ├── InternshipData.xlsx
│   └── new_records.xlsx
└── logs/
    └── pipeline.log
```

## Setup Instructions

1. Install Python and MySQL.
2. Install dependencies:

   `pip install -r requirements.txt`

3. Create a `.env` file in the project directory with:
   `Db_host=[Your host]`
   `Db_user=[Your username]`
   `Db_PW=[Your password]`

4. Place the input Excel files inside the `data` folder:
   - InternshipData.xlsx
   - new_records.xlsx

5. Ensure the MySQL user has permission to create and modify the database.

## Running the Pipeline

Run:
`python main.py`

The pipeline creates the destination table if it does not exist, checks existing order IDs, inserts new records, and validates the final record count.

## Idempotency and Incremental Loading

The pipeline checks existing order IDs before insertion.

- Existing records are skipped.
- New records are inserted.
- Re-running the same input does not create duplicates.

## Logging

Execution details are stored in:

`logs/pipeline.log`

The log records successful executions and failures.

## Scheduling

The pipeline is designed to run using Windows Task Scheduler. Configure a daily trigger that executes `main.py` using the installed Python interpreter.

## Validation

The pipeline validates:
- Input order IDs are not missing.
- Input order IDs are not duplicated.
- Final record count matches the number of unique order IDs.
