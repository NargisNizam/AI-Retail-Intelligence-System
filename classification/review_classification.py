
import pandas as pd
import re
from pathlib import Path

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "classification"

OUTPUT_DIR.mkdir(exist_ok=True)

# =====================================
# 2. LOAD DATA
# =====================================

reviews = pd.read_csv(
    BASE_DIR / "reviews.csv"
)

orders = pd.read_csv(
    DATA_DIR / "cleaned_orders.csv"
)

products = pd.read_csv(
    DATA_DIR / "cleaned_products.csv"
)

print("Reviews loaded:", len(reviews))

# =====================================
# 3. CLASSIFICATION RULES
# =====================================

RULES = {
    "Product Defect": [
        r"\bcrack(ed)?\b",
        r"\bbroken\b",
        r"\bdefect(ive)?\b",
        r"\bnot working\b",
        r"\bstopped working\b",
        r"\bkeep(s)? switching off\b",
        r"\boverheat(s|ed|ing)?\b",
        r"\bmalfunction(ing)?\b",
        r"\bdamaged product\b",
        r"\bfaulty\b"
    ],

    "Billing": [
        r"\brefund\b",
        r"\binvoice\b",
        r"\bcharged\b",
        r"\badditional fee\b",
        r"\bdiscount\b",
        r"\bbilling\b",
        r"\bpayment\b",
        r"\bwrong amount\b",
        r"\bextra amount\b"
    ],

    "Delivery": [
        r"\blate\b",
        r"\bdelivery\b",
        r"\bcourier\b",
        r"\btracking\b",
        r"\bwrong address\b",
        r"\bpostponed\b",
        r"\bshipping\b",
        r"\bparcel arrived\b"
    ],

    "Order Fulfillment": [
        r"\bmissing\b",
        r"\bdifferent product\b",
        r"\bdifferent colour\b",
        r"\bwrong product\b",
        r"\bwrong item\b",
        r"\bempty box\b",
        r"\baccessory\b",
        r"\bpart of my order\b"
    ],

    "Positive Feedback": [
        r"\bperfectly\b",
        r"\bexcellent\b",
        r"\bsatisfied\b",
        r"\bgreat\b",
        r"\bdefinitely purchase again\b",
        r"\bgood\b",
        r"\bhappy\b",
        r"\bquality\b"
    ]
}

# =====================================
# 4. CLASSIFICATION FUNCTION
# =====================================

def classify_review(review):

    if pd.isna(review):
        return "Order Fulfillment", "Low"

    text = str(review).lower()

    scores = {}

    for category, patterns in RULES.items():

        scores[category] = sum(
            bool(re.search(pattern, text))
            for pattern in patterns
        )

    # Highest matching score
    best_category = max(
        scores,
        key=scores.get
    )

    # No matching keyword
    if scores[best_category] == 0:
        return "Order Fulfillment", "Low"

    # Multiple categories with same score
    matched = [
        category
        for category, score in scores.items()
        if score == scores[best_category]
    ]

    if len(matched) > 1:
        return best_category, "Medium"

    return best_category, "High"


# =====================================
# 5. APPLY CLASSIFICATION
# =====================================

results = reviews["review_text"].apply(
    classify_review
)

reviews["category"] = results.apply(
    lambda x: x[0]
)

reviews["confidence"] = results.apply(
    lambda x: x[1]
)

# =====================================
# 6. CLASSIFICATION SUMMARY
# =====================================

print("\n===== REVIEW CLASSIFICATION =====")

summary = (
    reviews["category"]
    .value_counts()
    .reindex(RULES.keys(), fill_value=0)
)

print(summary)

summary.to_csv(
    OUTPUT_DIR / "classification_summary.csv"
)

# =====================================
# 7. SAVE CLASSIFIED REVIEWS
# =====================================

reviews.to_csv(
    OUTPUT_DIR / "classified_reviews.csv",
    index=False
)

# =====================================
# 8. DEFECT COMPLAINT ANALYSIS
# =====================================

review_orders = reviews.merge(
    orders[["order_id", "product_id"]],
    on="order_id",
    how="left",
    validate="many_to_one"
)

review_products = review_orders.merge(
    products[["product_id", "product_name"]],
    on="product_id",
    how="left",
    validate="many_to_one"
)

# Total reviews per product
total_reviews = (
    review_products.groupby("product_name")
    .size()
    .rename("total_reviews")
)

# Defect complaints per product
defect_reviews = (
    review_products[
        review_products["category"] == "Product Defect"
    ]
    .groupby("product_name")
    .size()
    .rename("defect_complaints")
)

defect_analysis = pd.concat(
    [total_reviews, defect_reviews],
    axis=1
).fillna(0)

defect_analysis["defect_complaints"] = (
    defect_analysis["defect_complaints"].astype(int)
)

# Defect complaint percentage
defect_analysis["defect_rate_pct"] = (
    defect_analysis["defect_complaints"] /
    defect_analysis["total_reviews"] * 100
)

defect_analysis = defect_analysis.sort_values(
    "defect_rate_pct",
    ascending=False
)

defect_analysis.to_csv(
    OUTPUT_DIR / "product_defect_rates.csv"
)

print("\n===== PRODUCT DEFECT ANALYSIS =====")
print(defect_analysis)

# =====================================
# 9. FINAL REPORT
# =====================================

print("\n===== FINAL REPORT =====")

print("Total Reviews:", len(reviews))

print("\nCategory Distribution:")
print(summary)

print("\nHighest Defect Complaint Rate:")
print(defect_analysis.head(1))

print("\nSaved Files:")
print("classified_reviews.csv")
print("classification_summary.csv")
print("product_defect_rates.csv")

print("\n===== CLASSIFICATION COMPLETED =====")
