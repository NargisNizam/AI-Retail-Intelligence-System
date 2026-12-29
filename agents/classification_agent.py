
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
CLASSIFICATION_DIR = BASE_DIR / "classification"


def get_classification_summary():
    file_path = CLASSIFICATION_DIR / "classification_summary.csv"
    return pd.read_csv(file_path)


def get_defect_rates():
    file_path = CLASSIFICATION_DIR / "product_defect_rates.csv"
    return pd.read_csv(file_path)


def analyze_complaints():
    summary = get_classification_summary()
    defects = get_defect_rates()

    result = "CUSTOMER COMPLAINT ANALYSIS\n"
    result += "-" * 40 + "\n"

    result += "\nReview Categories:\n"

    for _, row in summary.iterrows():
        result += (
            f"- {row.iloc[0]}: {row.iloc[1]}\n"
        )

    result += "\nProduct Defect Rates:\n"

    for _, row in defects.iterrows():
        result += (
            f"- {row.iloc[0]}: {row.iloc[-1]}%\n"
        )

    return result


if __name__ == "__main__":
    print(analyze_complaints())
