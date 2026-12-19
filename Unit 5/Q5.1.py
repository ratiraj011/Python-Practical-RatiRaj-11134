# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 05
# QUESTION NO : 5.1

import pandas as pd
import numpy as np

# ------------------------------------------------
# STEP 1: Create sales transaction data
# ------------------------------------------------

data = [
    [1001, "2026-12-01", "North", "Electronics", "Laptop", 2, 50000],
    [1002, "2026-12-02", "South", "Clothing", "Shirt", 5, 800],
    [1003, "2026-12-03", "East", "Electronics", "Mobile", 3, 15000],
    [1004, "2026-12-04", "West", "Furniture", "Chair", 4, 2500],
    [1005, "2026-12-05", "North", "Clothing", "Jeans", 3, 1800],
    [1006, "2026-12-06", "South", "Electronics", "Laptop", np.nan, 52000],
    [1007, "2026-12-07", "East", "Furniture", "Table", 2, np.nan],
    [1008, "2026-12-08", "West", "Clothing", "Shirt", 6, 750],
    [1009, "2026-12-09", "North", "Electronics", "Mobile", 4, 14000],
    [1010, "2026-12-10", "South", "Furniture", "Chair", 3, 2800],
    [1011, "2026-12-11", "East", "Clothing", "Jeans", 5, 1700],
    [1012, "2026-12-12", "West", "Electronics", "Laptop", 1, 55000],
    [1013, "2026-12-13", "North", "Furniture", "Table", 2, 6000],
    [1014, "2026-12-14", "South", "Clothing", "Shirt", 4, 850],
    [1015, "2026-12-15", "East", "Electronics", "Mobile", 2, 16000],
    [1016, "2026-12-16", "West", "Furniture", "Chair", np.nan, 2600],
    [1017, np.nan, "North", "Clothing", "Jeans", 3, 1900],
    [1018, "2026-12-18", np.nan, "Electronics", "Laptop", 2, 51000]
]

columns = [
    "Order_ID", "Date", "Region", "Category",
    "Product", "Units_Sold", "Unit_Price"
]

df = pd.DataFrame(data, columns=columns)

# Add two duplicate rows
df = pd.concat(
    [df, df.iloc[[2, 7]]],
    ignore_index=True
)

print("ORIGINAL DATAFRAME:")
print(df.to_string(index=False))


# ------------------------------------------------
# STEP 2: Check missing values and duplicates
# ------------------------------------------------

print("\nMISSING VALUES BEFORE CLEANING:")
print(df.isnull().sum())

print("\nNUMBER OF DUPLICATE ROWS:")
print(df.duplicated().sum())


# ------------------------------------------------
# STEP 3: Remove duplicate rows
# ------------------------------------------------

df = df.drop_duplicates()

print("\nDATAFRAME AFTER REMOVING DUPLICATES:")
print(df.to_string(index=False))

print("\nTotal Rows After Removing Duplicates:", len(df))


# ------------------------------------------------
# STEP 4: Handle missing values
# ------------------------------------------------

# Numeric columns: replace missing values with median
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Categorical and date columns: replace with mode
df["Date"] = df["Date"].fillna(df["Date"].mode()[0])

df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Product"] = df["Product"].fillna(
    df["Product"].mode()[0]
)

print("\nDATAFRAME AFTER MISSING VALUE IMPUTATION:")
print(df.to_string(index=False))

print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())


# ------------------------------------------------
# STEP 5: Calculate Total_Sales using Series
# arithmetic and index alignment
# ------------------------------------------------

units_series = df["Units_Sold"]
price_series = df["Unit_Price"]

# Pandas aligns both Series using their index labels
df["Total_Sales"] = units_series * price_series

print("\nDATAFRAME WITH TOTAL SALES:")
print(df.to_string(index=False))


# ------------------------------------------------
# STEP 6: Filtering using loc
# ------------------------------------------------

print("\nLOC FILTERING:")
print("Orders from North Region:")

north_orders = df.loc[
    df["Region"] == "North",
    ["Order_ID", "Product", "Units_Sold", "Total_Sales"]
]

print(north_orders.to_string(index=False))


# ------------------------------------------------
# STEP 7: Filtering using iloc
# ------------------------------------------------

print("\nILOC FILTERING:")
print("First five rows and first four columns:")

first_five = df.iloc[0:5, 0:4]

print(first_five.to_string(index=False))


# ------------------------------------------------
# STEP 8: Grouping by Region
# ------------------------------------------------

print("\nREGION-WISE SALES SUMMARY:")

region_summary = df.groupby("Region").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Revenue=("Total_Sales", "sum"),
    Average_Revenue=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(region_summary.round(2))


# ------------------------------------------------
# STEP 9: Grouping by Category
# ------------------------------------------------

print("\nCATEGORY-WISE SALES SUMMARY:")

category_summary = df.groupby("Category").agg(
    Total_Units=("Units_Sold", "sum"),
    Average_Units=("Units_Sold", "mean"),
    Total_Revenue=("Total_Sales", "sum"),
    Average_Revenue=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(category_summary.round(2))


# ------------------------------------------------
# STEP 10: Grouping by Region and Category
# ------------------------------------------------

print("\nREGION AND CATEGORY-WISE SUMMARY:")

combined_summary = df.groupby(
    ["Region", "Category"]
).agg(
    Total_Sales=("Total_Sales", "sum"),
    Average_Sales=("Total_Sales", "mean"),
    Order_Count=("Order_ID", "count")
)

print(combined_summary.round(2))


# ------------------------------------------------
# STEP 11: Statistical description
# ------------------------------------------------

print("\nDESCRIPTIVE STATISTICS:")

print(df[[
    "Units_Sold", "Unit_Price", "Total_Sales"
]].describe().round(2))


# ------------------------------------------------
# STEP 12: Final summary
# ------------------------------------------------

print("\nFINAL SUMMARY")
print("Total Transactions:", len(df))
print("Total Revenue:", df["Total_Sales"].sum())
print("Average Order Value:", round(df["Total_Sales"].mean(), 2))
print("Highest Order Value:", df["Total_Sales"].max())
print("Lowest Order Value:", df["Total_Sales"].min())

print("\nSales Data Analysis Completed Successfully!")