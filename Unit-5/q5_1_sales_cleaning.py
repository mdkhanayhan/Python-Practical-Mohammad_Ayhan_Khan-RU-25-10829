# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import os

import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)

# ---- 1. Build raw data (15 rows + 2 duplicates, with NaN values) ----
data = [
    ("O1001", "2026-11-01", "North", "Electronics", "Laptop", 2, 55000.0),
    ("O1002", "2026-11-02", "South", "Electronics", "Phone", 5, 18000.0),
    ("O1003", "2026-11-03", "East", "Furniture", "Chair", 10, 3500.0),
    ("O1004", "2026-11-04", "West", "Stationery", "Notebook", np.nan, 60.0),
    ("O1005", "2026-11-05", "North", "Furniture", "Desk", 3, 8200.0),
    ("O1006", "2026-11-06", "South", "Stationery", "Pen Pack", 40, 120.0),
    ("O1007", "2026-11-07", "East", "Electronics", "Tablet", 4, 24000.0),
    ("O1008", "2026-11-08", "West", "Furniture", "Sofa", 1, 32000.0),
    ("O1009", "2026-11-09", "North", "Stationery", "Stapler", 25, np.nan),
    ("O1010", "2026-11-10", "South", "Furniture", "Bookshelf", 2, 6500.0),
    ("O1011", "2026-11-11", np.nan, "Electronics", "Monitor", 6, 12000.0),
    ("O1012", "2026-11-12", "East", "Stationery", "Marker Set", 30, 250.0),
    ("O1013", "2026-11-13", "West", np.nan, "Keyboard", 12, 1500.0),
    ("O1014", "2026-11-14", "North", "Electronics", "Mouse", 20, 700.0),
    ("O1015", "2026-11-15", "South", "Furniture", "Lamp", 8, 1800.0),
]
cols = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=cols)
df = pd.concat([df, df.iloc[[2, 7]]], ignore_index=True)  # 2 intentional duplicate rows
df.to_csv(os.path.join(BASE, "sales_raw.csv"), index=False)

print("RAW DATA SHAPE:", df.shape)
print("Duplicate rows:", df.duplicated().sum())
print("Missing values per column:\n", df.isna().sum(), "\n")

# ---- 2. Clean ----
df = df.drop_duplicates().reset_index(drop=True)
df["Date"] = pd.to_datetime(df["Date"])
for col in ("Units_Sold", "Unit_Price"):
    df[col] = df[col].fillna(df[col].median())      # numeric -> median
for col in ("Region", "Category"):
    df[col] = df[col].fillna(df[col].mode()[0])     # categorical -> mode
print("CLEANED SHAPE:", df.shape, "| Missing values left:", int(df.isna().sum().sum()), "\n")

# ---- 3. Series arithmetic with index alignment on Order_ID ----
df = df.set_index("Order_ID")
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price   # aligned on Order_ID index
print(df.head(), "\n")

# ---- 4. loc / iloc filtering ----
print("High-value orders (loc, Total_Sales > 50000):")
print(df.loc[df["Total_Sales"] > 50000, ["Region", "Product", "Total_Sales"]], "\n")
print("Orders O1005 to O1008 (label slice with loc):")
print(df.loc["O1005":"O1008", ["Product", "Units_Sold", "Total_Sales"]], "\n")
print("First 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4], "\n")

# ---- 5. Grouped summaries ----
print("Sales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Sales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("describe():")
print(df.describe().round(2))

df.to_csv(os.path.join(BASE, "sales_clean.csv"))
print("\nSaved: sales_raw.csv, sales_clean.csv")
