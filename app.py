
from flask import Flask, request, jsonify, render_template
from pathlib import Path
import pandas as pd

from agents.manager_agent import manager_agent

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent


def load_csv(file_path):
    """Load a CSV file safely."""
    path = BASE_DIR / file_path

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(path)


@app.route("/")
def home():
    return render_template("index.html")


# =====================================
# DASHBOARD API - REAL DATA
# =====================================

@app.route("/api/dashboard")
def dashboard():
    try:
        sales = load_csv("data/completed_sales.csv")
        orders = load_csv("data/cleaned_orders.csv")
        reviews = load_csv("classification/classified_reviews.csv")
        monthly = load_csv("data/monthly_sales.csv")

        total_revenue = float(sales["net_revenue"].sum())
        total_orders = int(len(orders))
        total_reviews = int(len(reviews))

        monthly_data = []

        for _, row in monthly.iterrows():
            monthly_data.append({
                "month": str(row["month"]),
                "revenue": float(row["net_revenue"])
            })

        return jsonify({
            "success": True,
            "total_revenue": total_revenue,
            "total_orders": total_orders,
            "total_reviews": total_reviews,
            "monthly_sales": monthly_data
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =====================================
# AI CHAT API
# =====================================

@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json() or {}
        question = data.get("question", "").strip()

        if not question:
            return jsonify({
                "success": False,
                "error": "Please enter a question."
            }), 400

        answer = manager_agent(question)

        return jsonify({
            "success": True,
            "answer": answer
        })

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500


# =====================================
# BACKEND HEALTH CHECK
# =====================================

@app.route("/api/health")
def health():
    return jsonify({
        "status": "online",
        "project": "AI Retail Intelligence System"
    })


# =====================================
# START APPLICATION
# =====================================

if __name__ == "__main__":
    print("=" * 45)
    print("AI RETAIL INTELLIGENCE SYSTEM")
    print("Flask Backend Starting...")
    print("=" * 45)

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
