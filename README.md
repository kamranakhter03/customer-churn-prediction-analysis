# Customer Churn Prediction & Analysis

<p align="justify">An end-to-end <strong>Customer Churn Prediction</strong> web application combining <strong>Python, Scikit-learn, SQL/PostgreSQL, Power BI, Flask, HTML, and CSS</strong> to analyze why customers leave, build a leak-free classification model on <strong>35,000 customer records</strong>, and deliver instant retention risk checks through a clean, user-friendly interface.</p>

> **Live Demo:** *Deployment URL will be added here once deployed on Render (`render.yaml`: `churn-predict-app`).*

---

## Power BI Dashboard

![Customer Churn Power BI Dashboard](dashboard/Customer_Churn_Dashboard.png)

---

## Application Screenshots

### Main Interface
![Customer Churn Prediction Home](screenshots/home-page.png)

### Example 1 — At-Risk Customer (`98.36%` Likely to Leave)
![Customer Churn Prediction Output](screenshots/prediction-churn.png)

### Example 2 — Loyal Customer (`0.64%` Likely to Stay)
![Customer Stay Prediction Output](screenshots/prediction-stay.png)

---

## Problem Statement

<p align="justify">Retaining existing customers is far more cost-effective than acquiring new ones. Because churned customers make up <strong>28.28%</strong> of this dataset, simple accuracy alone is misleading — a model must identify as many genuinely at-risk customers as possible (<strong>high Churn Recall</strong>) while keeping a strong balance with Precision and F1-Score.</p>

---

## Data Quality Audit & Leakage Check

- **Dataset:** `data/customer_churn_dataset.csv` — **35,000 rows × 36 columns**, `0` duplicate rows.
- **Hidden Missing Values Found & Fixed:** Pandas parses the literal `"None"` string inside `internet_service` as `NaN` (**2,795 rows**). Restored cleanly to the `"None"` category.
- **Outliers:** High complaint counts, support tickets, and longer tenures reflect real customer behavior and were intentionally retained.
- **Subtle Target Leakage Caught (`customer_lifetime_value`):** Comparing `customer_lifetime_value / (tenure_months * monthly_charges)` revealed a clear future-retention signal (`No` median `1.203` vs `Yes` median `0.932`). It was **excluded** alongside `churn_risk_score` and `churn_reason` so the final model stays realistic and honest.

---

## Feature Selection (36 Original Columns → 15 Clean Inputs)

<p align="justify">Using categorical churn-rate spread, numerical correlation, collinearity checks, and target-leakage inspection, noisy/redundant/leakage columns were removed and <strong>15 high-signal, leak-free features</strong> (<strong>21 encoded features</strong>) were selected — matching the Flask web form 1-to-1:</p>

- **Plan & Account (6):** `customer_segment`, `contract_type`, `tenure_months`, `monthly_charges`, `discount_percent`, `cross_sell_products`
- **Payment & Support (4):** `payment_method`, `auto_payment`, `online_security`, `tech_support`
- **Recent Experience (5):** `customer_satisfaction`, `complaints_last_year`, `support_tickets_last_6_months`, `late_payments_last_year`, `last_interaction_days`

---

## EDA & Model Evaluation Visualizations

### Exploratory Data Analysis
![Customer Churn EDA](screenshots/eda-overview.png)

### Confusion Matrix, ROC Curve & Precision-Recall Curve
![Customer Churn Model Evaluation](screenshots/model-evaluation.png)

---

## Model Comparison (Validation Set — 7,000 Customers)

Strict **60% Train (`21,000`) / 20% Validation (`7,000`) / 20% Test (`7,000`)** stratified split. Threshold tuned **strictly on Validation**.

| Model | Val Threshold | Val Accuracy | Val Precision | Val Recall (Churn) | Val F1 (Churn) | Val ROC-AUC | Val PR-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Gradient Boosting** | **0.3334** | **81.16%** | **64.49%** | **74.23%** | **69.02%** | **0.8774** | **0.7633** |
| Random Forest | 0.3356 | 80.64% | 63.46% | 74.33% | 68.47% | 0.8715 | 0.7535 |
| Logistic Regression (Balanced) | 0.5718 | 80.56% | 63.42% | 73.77% | 68.21% | 0.8743 | 0.7545 |
| Logistic Regression (Default) | 0.2977 | 79.49% | 60.70% | 77.82% | 68.20% | 0.8744 | 0.7552 |
| Decision Tree (max_depth=6) | 0.3659 | 78.87% | 61.09% | 69.58% | 65.06% | 0.8386 | 0.6609 |

### Final Selected Model: `Gradient Boosting` (Threshold: `0.3334`)

Unseen Test Set (**7,000 customers**):
- **Test Accuracy:** **`80.73%`**
- **Test Precision (Churn):** **`63.63%`**
- **Test Recall (Churn):** **`74.39%`** (`1,473 / 1,980` churners caught — **+16.39 pts** over default baseline!)
- **Test F1-Score (Churn):** **`68.59%`**
- **Test ROC-AUC:** **`0.8736`** | **Test PR-AUC:** **`0.7428`**
- **Confusion Matrix:** `[[4178, 842], [507, 1473]]`

---

## How to Clone & Run Locally

```bash
git clone https://github.com/kamranakhter03/customer-churn-prediction-analysis.git
cd customer-churn-prediction-analysis
python -m venv .venv
.venv\Scripts\Activate.ps1   # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app/app.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## Author

**Developed By Er. Kamran Akhter**

- Portfolio: [https://kamranakhter03.github.io/](https://kamranakhter03.github.io/)
- GitHub: [https://github.com/kamranakhter03](https://github.com/kamranakhter03)
- LinkedIn: [https://www.linkedin.com/in/kamranakhter03/](https://www.linkedin.com/in/kamranakhter03/)

## License

MIT License — see [LICENSE](LICENSE).
