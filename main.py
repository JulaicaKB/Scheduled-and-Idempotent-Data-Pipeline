import pandas as pd
import mysql.connector
import os
import logging

from pathlib import Path
from dotenv import load_dotenv

dir=Path(__file__).resolve().parent

load_dotenv(dir/".env")

og_file= dir/"data"/"InternshipData.xlsx"
n_file=dir/"data"/"new_records.xlsx"
log_file=dir/"logs"/"pipeline.log"

logging.basicConfig(filename=log_file,level=logging.INFO,format="%(asctime)s - %(levelname)s - %(message)s")

con=None
cursor=None

try:
    og_df=pd.read_excel(og_file)
    incoming_df=pd.read_excel(n_file)

    #Combining datasets
    df=pd.concat([og_df, incoming_df],ignore_index=True)

    #Standardizing column names
    df.columns = ["order_id", "region", "country", "item_type","sales_channel", "order_priority", "order_date",
        "ship_date", "units_sold", "unit_price", "unit_cost","total_revenue", "total_cost", "total_profit"]

    #Convverting date columns
    df["order_date"]=pd.to_datetime(df["order_date"]).dt.date

    df["ship_date"]=pd.to_datetime(df["ship_date"]).dt.date

    print("Original records:", len(og_df))
    print("New incoming records:", len(incoming_df))
    print("Total records to process:", len(df))

    #Checking for duplicate IDs within the input files
    if df["order_id"].duplicated().any():
        raise ValueError("Duplicate order IDs found in input data.")

    #Checking that the input IDs are valid
    if df["order_id"].isnull().any():
        raise ValueError("Missing order IDs found in input data.")

    con=mysql.connector.connect(host=os.getenv("Db_host"),user=os.getenv("Db_user"),password=os.getenv("Db_PW"))
    print("MySQL connection established!")
    cursor=con.cursor()

    #Creating database if it doesnt exist
    cursor.execute("create database if not exists internship_db")
    cursor.execute("use internship_db")

    cursor.execute("""create table if not exists ExampleData_Task3(
            order_id BIGINT PRIMARY KEY,
            region VARCHAR(100),
            country VARCHAR(100),
            item_type VARCHAR(100),
            sales_channel VARCHAR(50),
            order_priority VARCHAR(20),
            order_date DATE,
            ship_date DATE,
            units_sold INT,
            unit_price DECIMAL(12,2),
            unit_cost DECIMAL(12,2),
            total_revenue DECIMAL(15,2),
            total_cost DECIMAL(15,2),
            total_profit DECIMAL(15,2))""")
    print("Task 03 table is ready.")

    cursor.execute("select order_id from ExampleData_Task3")
    existing_ids={row[0] for row in cursor.fetchall()}
    print("Existing records in database:", len(existing_ids))

#Filtering
    new_recs=df[~df["order_id"].isin(existing_ids)]
    skipped_records = len(df) - len(new_recs)
    print("New records identified:", len(new_recs))
    print("Existing records skipped:", skipped_records)
    sql="""insert into ExampleData_Task3 (
            order_id, region, country, item_type,
            sales_channel, order_priority, order_date,
            ship_date, units_sold, unit_price, unit_cost,
            total_revenue, total_cost, total_profit
        )
        values(%s, %s, %s, %s, %s, %s, %s,%s, %s, %s, %s, %s, %s, %s)
    """
    rows=list(new_recs.itertuples(index=False, name=None))
    inserted_records = 0
    if len(rows) > 0:
        cursor.executemany(sql, rows)
        inserted_records = cursor.rowcount
    con.commit()
    print("Records inserted:", inserted_records)
    cursor.execute("""select count(*) as total_records, count(distinct order_id) as unique_orders from ExampleData_Task3""")

    total_records, unique_orders=cursor.fetchone()

    if total_records!=unique_orders:
        raise RuntimeError("Duplicate order IDs detected!")

    print("Total records in database:", total_records)
    print("Unique order IDs:", unique_orders)

    print("Pipeline completed successfully!")

    # Record successful execution
    logging.info(
        "SUCCESS | Read: %s | Inserted: %s | Skipped: %s | Total: %s",
        len(df),
        inserted_records,
        skipped_records,
        total_records
    )

except Exception as e:
    if con is not None and con.is_connected():
        con.rollback()
    print("Pipeline failed:", e)
    logging.exception("Pipeline execution failed")
finally:
    if cursor is not None:
        cursor.close()
    if con is not None and con.is_connected():
        con.close()
    print("Database connection closed.")
