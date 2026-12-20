# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID": list(range(1001, 1016)),
    "Date": pd.date_range("2026-01-05", periods=15, freq="7D"),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", np.nan, "East", "West", "North", "South", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 np.nan, "Electronics", "Clothing"],
    "Product": ["Phone", "Jacket", "Rice", "Laptop", "Shirt", "Oil", "Tablet", "Jeans",
                "Wheat", "Camera", "Dress", "Sugar", "Shoes", "Speaker", "Scarf"],
    "Units_Sold": [5, 12, 40, 3, 25, 30, np.nan, 18, 55, 4, 20, 35, 15, 9, np.nan],
    "Unit_Price": [15000, 2500, 60, 55000, 900, 150, 20000, 1800, 45, np.nan, 2200, 50, 3000, 4500, 400],
}
df = pd.DataFrame(data)
# Add 2 exact duplicate rows (copies of rows 4 and 9)
df = pd.concat([df, df.iloc[[4, 9]]], ignore_index=True)

print("RAW DATA:", df.shape)
print("Duplicates:", df.duplicated().sum(), "| Missing values:\n", df.isna().sum(), "\n")

# 1. Remove duplicates
df = df.drop_duplicates().reset_index(drop=True)
print("After removing duplicates:", df.shape)

# 2. Impute: numeric -> median, categorical -> mode
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])
print("Missing after cleaning:", int(df.isna().sum().sum()), "\n")

# 3. Total_Sales via Series arithmetic (aligned on index)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

# 4. loc / iloc filtering
print("High-value orders (loc, Total_Sales > 50000):")
print(df.loc[df["Total_Sales"] > 50000, ["Order_ID", "Region", "Product", "Total_Sales"]], "\n")
print("First 3 rows, first 4 columns (iloc):")
print(df.iloc[:3, :4], "\n")

# 5. Grouped summaries
print("Sales by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")
print("Sales by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]).round(2), "\n")

# 6. describe()
print("Statistical description:")
print(df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe().round(2))

df.to_csv("cleaned_sales.csv", index=False)