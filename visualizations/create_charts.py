
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
CLASS_DIR = BASE_DIR / "classification"
OUTPUT_DIR = BASE_DIR / "visualizations"

OUTPUT_DIR.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

# =====================================
# 2. LOAD DATA
# =====================================

sales = pd.read_csv(DATA_DIR / "completed_sales.csv")

reviews = pd.read_csv(
    CLASS_DIR / "classified_reviews.csv"
)

defects = pd.read_csv(
    CLASS_DIR / "product_defect_rates.csv"
)

# =====================================
# 3. CUSTOMER REVIEW CATEGORY CHART
# =====================================

category_counts = reviews["category"].value_counts()

plt.figure(figsize=(10, 6))

sns.barplot(
    x=category_counts.values,
    y=category_counts.index
)

plt.title("Customer Review Classification")
plt.xlabel("Number of Reviews")
plt.ylabel("Category")

for i, value in enumerate(category_counts.values):
    plt.text(value, i, f" {value}", va="center")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "review_categories.png",
    dpi=300
)

plt.close()

# =====================================
# 4. PRODUCT DEFECT RATE CHART
# =====================================

defects = defects.sort_values(
    "defect_rate_pct",
    ascending=False
)

plt.figure(figsize=(11, 7))

sns.barplot(
    data=defects,
    x="defect_rate_pct",
    y="product_name"
)

plt.title("Product Defect Complaint Rate")
plt.xlabel("Defect Complaint Rate (%)")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "product_defect_rates.png",
    dpi=300
)

plt.close()

# =====================================
# 5. TOP PRODUCTS BY REVENUE
# =====================================

product_sales = (
    sales.groupby("product_name")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(11, 7))

sns.barplot(
    x=product_sales.values,
    y=product_sales.index
)

plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (PKR)")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_products_revenue.png",
    dpi=300
)

plt.close()

# =====================================
# 6. MONTHLY SALES TREND
# =====================================

sales["order_date"] = pd.to_datetime(
    sales["order_date"]
)

sales["month"] = sales["order_date"].dt.to_period("M")

monthly = (
    sales.groupby("month")["net_revenue"]
    .sum()
)

plt.figure(figsize=(11, 6))

plt.plot(
    monthly.index.astype(str),
    monthly.values,
    marker="o",
    linewidth=2
)

plt.title("Monthly Sales Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "monthly_sales_trend.png",
    dpi=300
)

plt.close()

# =====================================
# 7. CITY-WISE REVENUE
# =====================================

city_sales = (
    sales.groupby("city")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=city_sales.index,
    y=city_sales.values
)

plt.title("City-Wise Revenue Analysis")
plt.xlabel("City")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=30)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "city_wise_revenue.png",
    dpi=300
)

plt.close()

# =====================================
# 8. CATEGORY-WISE REVENUE
# =====================================

category_sales = (
    sales.groupby("category")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(9, 7))

plt.pie(
    category_sales.values,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Revenue Share by Product Category")

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "category_revenue.png",
    dpi=300
)

plt.close()

# =====================================
# 9. SAVE CHART SUMMARY
# =====================================

print("\n========== VISUALIZATION REPORT ==========")

print("Review Categories:")
print(category_counts)

print("\nTop Revenue Products:")
print(product_sales)

print("\nMonthly Revenue:")
print(monthly)

print("\nCity Revenue:")
print(city_sales)

print("\nProduct Defect Rates:")
print(defects[["product_name", "defect_rate_pct"]])

print("\n6 charts generated successfully!")

print("\nOutput Folder:", OUTPUT_DIR)

print("\n========== STEP 5 COMPLETED ==========")
