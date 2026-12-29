
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ---------------------------------
# 1. Project paths
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
VISUAL_DIR = BASE_DIR / "visualizations"

VISUAL_DIR.mkdir(exist_ok=True)

# ---------------------------------
# 2. Load cleaned sales data
# ---------------------------------

sales = pd.read_csv(
    DATA_DIR / "completed_sales.csv"
)

sales["order_date"] = pd.to_datetime(
    sales["order_date"]
)

sns.set_theme(style="whitegrid")

print("\n========== SALES ANALYSIS ==========")

# ---------------------------------
# 3. Total business revenue
# ---------------------------------

total_revenue = sales["net_revenue"].sum()

print("\nTotal Revenue After Discounts:")
print(f"PKR {total_revenue:,.2f}")

# ---------------------------------
# 4. Top performing products
# ---------------------------------

product_sales = (
    sales.groupby("product_name")
    .agg(
        total_units=("units", "sum"),
        total_revenue=("net_revenue", "sum")
    )
    .sort_values(
        "total_revenue",
        ascending=False
    )
)

print("\n========== TOP PRODUCTS ==========")
print(product_sales)

product_sales.to_csv(
    DATA_DIR / "product_performance.csv"
)

# ---------------------------------
# 5. Monthly sales trends
# ---------------------------------

sales["month"] = (
    sales["order_date"].dt.to_period("M").astype(str)
)

monthly_sales = (
    sales.groupby("month")["net_revenue"]
    .sum()
)

print("\n========== MONTHLY SALES ==========")
print(monthly_sales)

monthly_sales.to_csv(
    DATA_DIR / "monthly_sales.csv"
)

plt.figure(figsize=(11, 5))

monthly_sales.plot(
    kind="line",
    marker="o",
    linewidth=2
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "monthly_sales.png",
    dpi=300
)

plt.close()

# ---------------------------------
# 6. Top 5 products chart
# ---------------------------------

top5 = product_sales.head(5)

plt.figure(figsize=(11, 6))

sns.barplot(
    x=top5["total_revenue"].values,
    y=top5.index
)

plt.title("Top 5 Products by Revenue")
plt.xlabel("Revenue (PKR)")
plt.ylabel("Product")

plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "top_products.png",
    dpi=300
)

plt.close()

# ---------------------------------
# 7. City-wise sales
# ---------------------------------

city_sales = (
    sales.groupby("city")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CITY SALES ==========")
print(city_sales)

city_sales.to_csv(
    DATA_DIR / "city_sales.csv"
)

plt.figure(figsize=(10, 5))

sns.barplot(
    x=city_sales.index,
    y=city_sales.values
)

plt.title("Revenue by City")
plt.xlabel("City")
plt.ylabel("Revenue (PKR)")
plt.xticks(rotation=30)
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "city_sales.png",
    dpi=300
)

plt.close()

# ---------------------------------
# 8. Category-wise sales
# ---------------------------------

category_sales = (
    sales.groupby("category")["net_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print("\n========== CATEGORY SALES ==========")
print(category_sales)

category_sales.to_csv(
    DATA_DIR / "category_sales.csv"
)

plt.figure(figsize=(9, 5))

category_sales.plot(
    kind="pie",
    autopct="%1.1f%%",
    ylabel=""
)

plt.title("Revenue Share by Category")
plt.tight_layout()

plt.savefig(
    VISUAL_DIR / "category_sales.png",
    dpi=300
)

plt.close()

# ---------------------------------
# 9. Final report
# ---------------------------------

print("\n========== FINAL REPORT ==========")

print("Highest Revenue Product:")
print(product_sales.index[0])

print("Highest Revenue City:")
print(city_sales.index[0])

print("Best Performing Category:")
print(category_sales.index[0])

print("\nAll visualizations saved successfully!")
print("========== EDA COMPLETED ==========")
