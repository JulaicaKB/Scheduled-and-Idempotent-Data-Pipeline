import pandas as pd
import random
from datetime import timedelta

#original dataset
df=pd.read_excel("data/InternshipData.xlsx")

#To get valid combinations 
products=(df[["Item Type", "Unit Price", "Unit Cost"]].drop_duplicates().to_dict("records"))
locations=(df[["Region", "Country"]].drop_duplicates().to_dict("records"))

channels=df["Sales Channel"].unique().tolist()
priorities=df["Order Priority"].unique().tolist()

#Generating 100 new records
n_recs=[]

for i in range(100):
    product=random.choice(products)
    location=random.choice(locations)
    units=random.randint(100, 10000)
    order_date=pd.Timestamp("2026-12-01")+timedelta(days=random.randint(0, 30))
    ship_date=order_date+timedelta(days=random.randint(1, 30))
    unit_price=product["Unit Price"]
    unit_cost=product["Unit Cost"]
    revenue=units*unit_price
    cost = units * unit_cost
    profit = revenue - cost
    n_recs.append({
        "Order ID": 999934233 + i,
        "Region": location["Region"],
        "Country": location["Country"],
        "Item Type": product["Item Type"],
        "Sales Channel": random.choice(channels),
        "Order Priority": random.choice(priorities),
        "Order Date": order_date,
        "Ship Date": ship_date,
        "Units Sold": units,
        "Unit Price": unit_price,
        "Unit Cost": unit_cost,
        "Total Revenue": revenue,
        "Total Cost": cost,
        "Total Profit": profit
    })

#Convert records into DataFrame
n_df = pd.DataFrame(n_recs)

#Saving new dataset
n_df.to_excel("data/new_records.xlsx", index=False)
print("New dataset created successfully!")
print("Records generated:", len(n_df))
print("First Order ID:", n_df["Order ID"].min())
print("Last Order ID:", n_df["Order ID"].max())
