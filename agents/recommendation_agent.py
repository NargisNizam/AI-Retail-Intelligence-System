
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
CLASSIFICATION_DIR = BASE_DIR / "classification"


def generate_recommendations():

    products = pd.read_csv(
        DATA_DIR / "product_performance.csv"
    )

    defects = pd.read_csv(
        CLASSIFICATION_DIR / "product_defect_rates.csv"
    )

    result = "BUSINESS RECOMMENDATIONS\n"
    result += "=" * 40 + "\n"

    # Top selling products
    top_product = products.sort_values(
        "total_revenue", ascending=False
    ).iloc[0]

    result += (
        f"\n1. Best Revenue Product: "
        f"{top_product['product_name']}\n"
    )

    result += (
        "Recommendation: Is product ki stock availability "
        "aur marketing maintain karein.\n"
    )

    # Highest defect rate
    worst_product = defects.sort_values(
        defects.columns[-1], ascending=False
    ).iloc[0]

    result += (
        f"\n2. Product Needing Quality Review: "
        f"{worst_product.iloc[0]}\n"
    )

    result += (
        "Recommendation: Is product ki quality aur "
        "customer complaints investigate karein.\n"
    )

    result += (
        "\n3. General Recommendation:\n"
        "Customer feedback regularly monitor karein, "
        "delivery process improve karein aur "
        "product quality checks maintain karein.\n"
    )

    return result


if __name__ == "__main__":
    print(generate_recommendations())
