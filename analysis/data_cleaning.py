
import pandas as pd
from pathlib import Path

# -----------------------------------
# 1. Project paths
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATASET_DIR = BASE_DIR
OUTPUT_DIR = BASE_DIR / "data"

OUTPUT_DIR.mkdir(exist_ok=True)

# -----------------------------------
# 2. Load original CSV files
# -----------------------------------

orders = pd.read_csv(DATASET_DIR / "orders.csv")
products = pd.read_csv(DATASET_DIR / "products.csv")
reviews = pd.read_csv(DATASET_DIR / "reviews.csv")

print("\n========== ORIGINAL DATA ==========")

print("Orders:", orders.shape)
print("Products:", products.shape)
print("Reviews:", reviews.shape)

# -----------------------------------
# 3. Check missing values
# -----------------------------------

print("\n========== MISSING VALUES ==========")

print("\nOrders:")
print(orders.isnull().sum())

print("\nProducts:")
print(products.isnull().sum())

print("\nReviews:")
print(reviews.isnull().sum())

# -----------------------------------
# 4. Remove duplicate records
# -----------------------------------

print("\n========== DUPLICATES ==========")

print("Orders duplicates:", orders.duplicated().sum())
print("Products duplicates:", products.duplicated().sum())
print("Reviews duplicates:", reviews.duplicated().sum())

orders = orders.drop_duplicates()
products = products.drop_duplicates()
reviews = reviews.drop_duplicates()

# -----------------------------------
# 5. Convert date column
# -----------------------------------

orders["order_date"] = pd.to_datetime(
    orders["order_date"],
    errors="coerce"
)

orders = orders.dropna(subset=["order_date"])

# -----------------------------------
# 6. Validate numeric values
# -----------------------------------

orders = orders[
    (orders["units"] > 0) &
    (orders["discount_pct"].between(0, 100))
]

products = products[
    products["price_pkr"] > 0
]

# -----------------------------------
# 7. Merge orders with products
# -----------------------------------

sales = orders.merge(
    products,
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Check unmatched products
print("\nUnmatched product records:",
      sales["product_name"].isna().sum())

sales = sales.dropna(subset=["product_name"])

# -----------------------------------
# 8. Calculate revenue
# -----------------------------------

sales["gross_revenue"] = (
    sales["units"] * sales["price_pkr"]
)

sales["discount_amount"] = (
    sales["gross_revenue"] *
    sales["discount_pct"] / 100
)

sales["net_revenue"] = (
    sales["gross_revenue"] -
    sales["discount_amount"]
)

# Only completed orders count as realized revenue
completed_sales = sales[
    sales["status"] == "Completed"
].copy()

# -----------------------------------
# 9. Save cleaned datasets
# -----------------------------------

orders.to_csv(
    OUTPUT_DIR / "cleaned_orders.csv",
    index=False
)

products.to_csv(
    OUTPUT_DIR / "cleaned_products.csv",
    index=False
)

reviews.to_csv(
    OUTPUT_DIR / "cleaned_reviews.csv",
    index=False
)

sales.to_csv(
    OUTPUT_DIR / "sales_with_revenue.csv",
    index=False
)

completed_sales.to_csv(
    OUTPUT_DIR / "completed_sales.csv",
    index=False
)

# -----------------------------------
# 10. Final report
# -----------------------------------

print("\n========== CLEANING REPORT ==========")

print("Original orders: 5015")
print("Cleaned orders:", len(orders))
print("Removed duplicates:", 5015 - len(orders))

print("Products:", len(products))
print("Reviews:", len(reviews))

print("\nOrder Status:")
print(orders["status"].value_counts())

print("\nTotal completed orders:",
      len(completed_sales))

print("\nGross Revenue (PKR):",
      completed_sales["gross_revenue"].sum())

print("\nDiscount Amount (PKR):",
      completed_sales["discount_amount"].sum())

print("\nNet Revenue (PKR):",
      completed_sales["net_revenue"].sum())

print("\nAll cleaned files saved in data folder!")

print("\n========== STEP 2 COMPLETED ==========")
