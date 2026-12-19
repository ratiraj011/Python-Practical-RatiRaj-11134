# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 04
# QUESTION NO : 4.3

import numpy as np

# ------------------------------------------------
# STEP 1: Generate 30-day sales dataset
# ------------------------------------------------

np.random.seed(42)

cities = ["Delhi", "Mumbai", "Raipur", "Bangalore"]
days = 30
stores = 4

# Generate 120 random sales values
sales_1d = np.random.randint(1000, 10000, size=120)

print("1D SALES ARRAY:")
print(sales_1d)

# Reshape into 30 rows and 4 columns
# Each row represents one day
sales = sales_1d.reshape(30, 4)

print("\n30-DAY SALES MATRIX (30 x 4):")
print(sales)


# ------------------------------------------------
# STEP 2: Create a 3D weekly view
# ------------------------------------------------

# Three 10-day periods, each containing 4 stores
weekly_view = sales.reshape(3, 10, 4)

print("\n3D SALES VIEW (3 x 10 x 4):")
print(weekly_view)


# ------------------------------------------------
# STEP 3: Row-wise statistics (daily)
# ------------------------------------------------

print("\nDAILY STATISTICS")

daily_sum = np.sum(sales, axis=1)
daily_mean = np.mean(sales, axis=1)
daily_std = np.std(sales, axis=1)
daily_best_store = np.argmax(sales, axis=1)

print("Daily Total Sales:")
print(daily_sum)

print("\nDaily Average Sales:")
print(daily_mean)

print("\nDaily Standard Deviation:")
print(daily_std)

print("\nBest Store Index Each Day:")
print(daily_best_store)


# ------------------------------------------------
# STEP 4: Column-wise statistics (store-wise)
# ------------------------------------------------

print("\nSTORE-WISE STATISTICS")

store_sum = np.sum(sales, axis=0)
store_mean = np.mean(sales, axis=0)
store_std = np.std(sales, axis=0)
store_best_day = np.argmax(sales, axis=0)

for i in range(stores):
    print("\nCity:", cities[i])
    print("Total Sales:", store_sum[i])
    print("Average Sales:", round(store_mean[i], 2))
    print("Standard Deviation:", round(store_std[i], 2))
    print("Best Sales Day:", store_best_day[i] + 1)


# ------------------------------------------------
# STEP 5: Extract specific week and store slices
# ------------------------------------------------

print("\nSLICING OPERATIONS")

# First 10-day period
print("First 10-Day Period:")
print(weekly_view[0])

# Sales of second store for all 30 days
print("\nMumbai Sales for 30 Days:")
print(sales[:, 1])

# First 5 days of third store
print("\nFirst 5 Days of Raipur Store:")
print(sales[:5, 2])

# All stores during days 11 to 20
print("\nSales from Day 11 to Day 20:")
print(sales[10:20, :])


# ------------------------------------------------
# STEP 6: Boolean indexing and outlier detection
# ------------------------------------------------

# Calculate 90th percentile
percentile_90 = np.percentile(sales, 90)

# Select values greater than 90th percentile
outliers = sales[sales > percentile_90]

print("\nOUTLIER ANALYSIS")

print("90th Percentile:", percentile_90)
print("Sales Above 90th Percentile:")
print(outliers)

# Find corresponding day and store positions
outlier_positions = np.argwhere(sales > percentile_90)

print("\nOutlier Positions (Day, Store Index):")
print(outlier_positions)


# ------------------------------------------------
# STEP 7: Broadcasting operations
# ------------------------------------------------

print("\nBROADCASTING OPERATIONS")

# Daily percentage share of each store
daily_percentage = (sales / daily_sum[:, np.newaxis]) * 100

print("Daily Store Percentage Share:")
print(np.round(daily_percentage, 2))

# Add 18% tax to every sales value
tax_rate = 0.18
sales_with_tax = sales * (1 + tax_rate)

print("\nSales After Adding 18% Tax:")
print(np.round(sales_with_tax, 2))


# ------------------------------------------------
# STEP 8: Introduce invalid values
# ------------------------------------------------

sales_invalid = sales.astype(float).copy()

# Introduce NaN and negative invalid values
sales_invalid[2, 1] = np.nan
sales_invalid[8, 3] = -1
sales_invalid[15, 0] = np.nan
sales_invalid[24, 2] = -1

print("\nDATASET WITH INVALID VALUES:")
print(sales_invalid)


# ------------------------------------------------
# STEP 9: Mask invalid values and replace with medians
# ------------------------------------------------

# Mask NaN, negative and zero values
masked_sales = np.ma.masked_where(
    (~np.isfinite(sales_invalid)) | (sales_invalid <= 0),
    sales_invalid
)

# Calculate median for each store, ignoring invalid values
store_medians = np.ma.median(masked_sales, axis=0)

print("\nMEDIAN SALES OF EACH STORE:")
print(store_medians)

# Replace invalid values with their respective store median
clean_sales = np.where(
    masked_sales.mask,
    np.broadcast_to(store_medians.filled(0), sales.shape),
    sales_invalid
)

print("\nCLEANED SALES DATASET:")
print(clean_sales)


# ------------------------------------------------
# STEP 10: Final summary
# ------------------------------------------------

print("\nFINAL SUMMARY")
print("Total Sales:", np.sum(clean_sales))
print("Average Sales:", round(np.mean(clean_sales), 2))
print("Highest Sales:", np.max(clean_sales))
print("Lowest Sales:", np.min(clean_sales))

# Best performing store
best_store_index = np.argmax(np.sum(clean_sales, axis=0))

print("Best Performing City:", cities[best_store_index])

print("\nAnalysis Completed Successfully!")