import pandas as pd
import random
from datetime import timedelta

#Reading original dataset for valid combinations
df=pd.read_excel("data/InternshipData.xlsx")

prod=df[["Item Type", "Unit Price", "Unit Cost"]].drop_duplicates().to_dict("records")
loc=df[["Region", "Country"]].drop_duplicates().to_dict("records")

chan=df["Sales Channel"].unique().tolist()
prior=df["Order Priority"].unique().tolist()

#Generating 100 new records
n_recs=[]

for i in range(100):
    product=random.choice(prod)
    location=random.choice(loc)
    units=random.randint(100, 10000)
    order_date=pd.Timestamp("2026-12-01") + timedelta(days=random.randint(0, 30))
    ship_date=order_date + timedelta(days=random.randint(1, 30))
    unit_price=product["Unit Price"]
    unit_cost=product["Unit Cost"]
    revenue=units*unit_price
    cost=units*unit_cost
    profit=revenue - cost
    n_recs.append({
        "Order ID": 999934333 + i,
        "Region": location["Region"],
        "Country": location["Country"],
        "Item Type": product["Item Type"],
        "Sales Channel": random.choice(chan),
        "Order Priority": random.choice(prior),
        "Order Date": order_date,
        "Ship Date": ship_date,
        "Units Sold": units,
        "Unit Price": unit_price,
        "Unit Cost": unit_cost,
        "Total Revenue": revenue,
        "Total Cost": cost,
        "Total Profit": profit
    })
new_df=pd.DataFrame(n_recs)
#Appending the new records to existing incoming dataset
existing_df=pd.read_excel("data/new_records.xlsx")
combined_df=pd.concat([existing_df, new_df], ignore_index=True)
combined_df.to_excel("data/new_records.xlsx", index=False)
print("Second batch generated successfully!")
print("New records generated:", len(new_df))
print("New ID range:", new_df["Order ID"].min(), "-", new_df["Order ID"].max())
print("Total incoming records:", len(combined_df))