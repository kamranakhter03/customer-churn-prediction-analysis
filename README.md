# Customer Churn Prediction & Analysis

An end-to-end **Customer Churn Prediction** project combining **Python, Machine Learning, SQL/PostgreSQL, Power BI, and Flask** to analyze churn patterns, identify key retention drivers, and predict customer churn probability in real time.

---

## Key Improvements

- **Zero Data Leakage**: Uses a strict **64% Train / 16% Validation / 20% Test** stratified split. Encoders, scalers, and models are fitted on **Train only**; decision threshold is tuned on **Validation only**.
- **Higher Churn Recall**: Original baseline Logistic Regression (at `0.50` threshold) only caught **58%** of churning customers. Comparing 5 models and validating the threshold improved **Churn Recall to 75.66%** (+17.66 pts!) and **Churn F1-Score to 68.57%**.
- **Runs Anywhere**: Notebook loads `data/customer_churn_dataset.csv` directly without requiring a local PostgreSQL setup.
- **Upgraded Flask App & Deployment**: Dark modern HTML/CSS UI, quick demo customer profiles, risk level pill (`Low` / `Medium` / `High`), probability bar, `/health` endpoint, lean `requirements.txt` with `gunicorn`, and `render.yaml`.

---

## Verified Model Performance (Unseen Test Set — 7,000 Customers)

Dataset: **35,000 records · 36 original columns · 20 selected input features (26 encoded)**. Overall churn rate: **28.28%**.

### Final Selected Model: `Gradient Boosting` (Validation Threshold: `0.3214`)

| Metric | Original Baseline (`0.50`) | Upgraded Model (`0.3214`) |
|---|---:|---:|
| Accuracy | 81.54% | **80.39%** |
| Churn Precision | 71.00% | **62.70%** |
| **Churn Recall** | 58.00% | **75.66%** (+17.66 pts) |
| **Churn F1-Score** | 64.00% | **68.57%** (+4.57 pts) |
| ROC-AUC | — | **0.8742** |
| PR-AUC | — | **0.7435** |

**Validation Comparison (All 5 Models):**

| Model | Val Threshold | Val Accuracy | Val Precision (Churn) | Val Recall (Churn) | Val F1 (Churn) | Val ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| **Gradient Boosting** ⭐ | 0.321 | 80.59% | 63.17% | 75.25% | **68.68%** | **0.8756** |
| Logistic Regression (Balanced) | 0.541 | 80.09% | 62.04% | 76.26% | 68.42% | 0.8730 |
| Logistic Regression (Baseline) | 0.320 | 80.14% | 62.19% | 76.01% | 68.41% | 0.8733 |
| Random Forest | 0.361 | 81.21% | 65.81% | 69.89% | 67.79% | 0.8684 |
| Decision Tree (max_depth=6) | 0.390 | 78.71% | 61.00% | 68.62% | 64.59% | 0.8328 |

**Confusion Matrix (Unseen Test Set):**
- Retained correctly predicted: **4,129** | False Positives: **891**
- Churn correctly detected: **1,498** | Churn missed (False Negatives): **482**

---

## Project Structure

```text
customer-churn-prediction-analysis/
├── app/
│   ├── app.py                              # Flask web app & JSON API
│   ├── static/style.css                    # Modern responsive styling
│   └── templates/index.html                # Prediction form & results UI
├── dashboard/
│   ├── Customer_Churn_Dashboard.pbix       # Power BI dashboard
│   └── Customer_Churn_Dashboard.png
├── data/customer_churn_dataset.csv         # 35,000 customer records
├── documentation/data_dictionary.csv
├── model/
│   ├── prediction_model.pkl                # Final Gradient Boosting model
│   ├── encoders.pkl                        # Saved OHE / Label encoders
│   ├── scaler.pkl                          # Saved StandardScaler
│   ├── feature_columns.pkl                 # Exact feature ordering
│   └── model_meta.json                     # Validated threshold & metrics
├── notebooks/Customer_Churn_Prediction.ipynb
├── sql/customer_churn_database_setup.sql
├── requirements.txt
├── render.yaml                             # Render deployment blueprint
└── README.md
```

---

## How to Run Locally

```bash
git clone https://github.com/kamranakhter03/customer-churn-prediction-analysis.git
cd customer-churn-prediction-analysis
pip install -r requirements.txt
python app/app.py
```

Open `http://127.0.0.1:5000` in your browser.

---

## Author

**Mohammad Kamran Akhter**
- GitHub: https://github.com/kamranakhter03
- LinkedIn: https://www.linkedin.com/in/kamranakhter03/

## License

MIT License — see [LICENSE](LICENSE).
