
# AI Retail Intelligence System

An AI-powered retail analytics platform designed to transform raw retail data into meaningful business insights using data analytics, customer review classification, Retrieval-Augmented Generation (RAG), and multi-agent AI architecture.

## Project Overview

The AI Retail Intelligence System helps retail businesses understand their sales performance, analyze customer feedback, retrieve company policies, and generate actionable business recommendations.

The system combines data analytics with intelligent AI agents through a custom web dashboard.

## Key Features

### 1. Data Analytics
- Total revenue analysis
- Sales performance tracking
- Top-selling product identification
- Monthly sales trends
- City-wise sales analysis
- Category-wise revenue analysis
- Discount and net revenue calculations

### 2. Customer Review Classification
Automatically classifies customer reviews into:

- Delivery
- Product Defect
- Billing
- Order Fulfillment
- Positive Feedback

Also generates classification summaries and product defect rates.

### 3. Knowledge Base & RAG
- Loads company policy documents
- Splits documents into smaller chunks
- Generates semantic embeddings
- Stores document vectors using ChromaDB
- Retrieves relevant information
- Provides answers based on company documents

### 4. Multi-Agent AI System

The platform includes five specialized agents:

| Agent | Responsibility |
|---|---|
| Manager Agent | Routes questions to the appropriate agent |
| Data Analyst Agent | Analyzes retail sales data |
| Classification Agent | Analyzes customer reviews |
| Knowledge Agent | Retrieves information from company policies |
| Recommendation Agent | Provides business improvement suggestions |

### 5. Interactive Dashboard
- Custom HTML interface
- Dark-themed dashboard
- Sales statistics
- Monthly revenue visualization
- AI Assistant chat interface
- Flask backend APIs

## Technologies Used

- Python
- Flask
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Scikit-learn
- Sentence Transformers
- ChromaDB
- HTML5
- CSS3
- JavaScript

## Project Structure

```text
AI-Retail-Intelligence-System/
│
├── agents/
│   ├── manager_agent.py
│   ├── data_analyst_agent.py
│   ├── classification_agent.py
│   ├── knowledge_agent.py
│   └── recommendation_agent.py
│
├── analysis/
│   ├── data_cleaning.py
│   └── eda_analysis.py
│
├── classification/
│   ├── review_classification.py
│   ├── classified_reviews.csv
│   ├── classification_summary.csv
│   └── product_defect_rates.csv
│
├── data/
│   ├── cleaned_orders.csv
│   ├── cleaned_products.csv
│   ├── cleaned_reviews.csv
│   ├── completed_sales.csv
│   ├── monthly_sales.csv
│   └── product_performance.csv
│
├── Knowledge_Base/
│   ├── Billing_Policy.txt
│   ├── Delivery_Policy.txt
│   ├── Order_Fulfillment.txt
│   ├── Product_Catalog.txt
│   ├── Return_Policy.txt
│   └── Warranty_Policy.txt
│
├── rag/
│   ├── build_rag.py
│   └── query_rag.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
├── templates/
│   └── index.html
│
├── visualizations/
│   └── create_charts.py
│
├── app.py
├── requirements.txt
└── README.md
```

## Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/NargisNizam/AI-Retail-Intelligence-System.git
```

### 2. Navigate to Project

```bash
cd AI-Retail-Intelligence-System
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Build RAG Database

```bash
python rag/build_rag.py
```

### 7. Run Application

```bash
python app.py
```

Open your browser:

http://127.0.0.1:5000

## Dataset

The project uses retail datasets containing:

- Orders
- Products
- Customer Reviews
- Company Policies

The data is cleaned, processed, analyzed, and used by the AI agents.

## Future Improvements

- Advanced predictive analytics
- Machine learning-based review classification
- Improved generative AI responses
- Real-time business intelligence
- Persistent cloud-based vector database
- Advanced dashboard visualizations

## Author

**Abdul Moiz**

AI Retail Intelligence System

---

*Built as a Course Final Hackathon Project.*
