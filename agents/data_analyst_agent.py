
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"


def get_total_revenue():
    sales = pd.read_csv(DATA_DIR / "completed_sales.csv")
    return sales["net_revenue"].sum()


def get_top_products(limit=5):
    products = pd.read_csv(DATA_DIR / "product_performance.csv")

    return products.sort_values(
        "total_revenue",
        ascending=False
    ).head(limit)

def get_monthly_sales():
    return pd.read_csv(DATA_DIR / "monthly_sales.csv")


def get_city_sales():
    return pd.read_csv(DATA_DIR / "city_sales.csv")


def analyze_sales():
    total = get_total_revenue()
    top_products = get_top_products()

    result = f"Total Revenue: PKR {total:,.2f}\n"
    result += "\nTop 5 Products:\n"

    for _, product in top_products.iterrows():
        result += (
            f"- {product['product_name']}: "
            f"PKR {product['total_revenue']:,.2f}\n"
        )

    return result


if __name__ == "__main__":
    print("DATA ANALYST AGENT")
    print("-" * 40)
    print(analyze_sales())
