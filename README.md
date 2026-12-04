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
- Scheduling configuration through Windows Task Scheduler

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
├── data/
│   ├── InternshipData.xlsx
│   └── new_records.xlsx
└── logs/
    └── .gitkeep
```

The `.env` file is created locally and is not uploaded to GitHub.

## Idempotency and Incremental Loading

The pipeline retrieves existing order IDs from the destination table and compares them with the incoming dataset.

- Existing records are skipped.
- Records with new IDs are inserted.
- Re-running the same input does not create duplicates.

## Scheduling

The pipeline can be configured to run periodically using Windows Task Scheduler. Configure a daily trigger to execute `main.py` using the installed Python interpreter, with the project directory specified as the working directory.

## Validation

The pipeline validates:
- Input order IDs are not missing.
- Input order IDs are not duplicated.
- Final record count matches the number of unique order IDs.

## Test Results

- Initial load: 10,100 records inserted.
- Repeated execution: 0 additional records inserted.
- New batch: 100 additional records inserted.
- Final database count: 10,200 records.
- Unique order IDs: 10,200.
- Success and failure logging tested.
