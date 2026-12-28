# ChurnPulse — Customer Churn Prediction & Analytics

An end-to-end **Customer Churn Prediction** system combining **Python, Machine Learning, SQL/PostgreSQL, Power BI, and Flask** to analyze churn patterns, visualize executive KPIs, and predict customer churn probability in real time.

*(Configured Render service name in `render.yaml`: `churnpulse-ml` — deploy via Render Blueprint)*

---

## Power BI Dashboard

The executive Power BI dashboard (`dashboard/Customer_Churn_Dashboard.pbix`) tracks overall churn and retention KPIs, contract type, auto payment, tech support, tenure, customer satisfaction, churn reasons, and retained vs. churned profiles.

![Customer Churn Power BI Dashboard](dashboard/Customer_Churn_Dashboard.png)

---

## Application Screenshots

### Main Prediction Interface (Redesigned `ChurnPulse` UI)
![ChurnPulse Home Page](screenshots/home-page.png)

### Real Prediction Output — High-Risk Customer (Churn)
![ChurnPulse Churn Prediction Output](screenshots/prediction-churn.png)

### Real Prediction Output — Loyal Customer (Stay)
![ChurnPulse Stay Prediction Output](screenshots/prediction-stay.png)

---

## Project Workflow

```text
                 Customer Dataset (35,000 rows)
                        ↓
          SQL / PostgreSQL & Direct CSV Loading
                        ↓
             Data Quality Checks & EDA
                        ↓
      ┌────────────────────────────────────┐
      ↓                                    ↓
Power BI Dashboard        Feature Selection (20 inputs -> 26 encoded)
      ↓                                    ↓
Business Insights          Train (64%) / Val (16%) / Test (20%) Split
                                           ↓
                         5-Model Comparison & Val Threshold Tuning
                                           ↓
                                 Saved Model Artifacts
                                           ↓
                                 ChurnPulse Flask App
```

---

## Key Business Insights

- **Month-to-Month** customers churn far more frequently (**41.13%**) than One Year (**13.31%**) and Two Year (**11.16%**) contracts.
- Customers without **Auto Payment** (**36.15%**) churn at more than double the rate of Auto Payment users (**17.82%**).
- Customers without **Tech Support** (**36.37%**) churn significantly more than supported customers (**14.89%**).
- **Online Security**, **discounts**, higher **tenure**, and higher **satisfaction** are all associated with stronger retention.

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
| **Gradient Boosting** | 0.321 | 80.59% | 63.17% | 75.25% | **68.68%** | **0.8756** |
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
│   ├── app.py                              # ChurnPulse Flask web app & JSON API
│   ├── static/style.css                    # Modern enterprise CSS
│   └── templates/index.html                # Prediction form & results UI
├── dashboard/
│   ├── Customer_Churn_Dashboard.pbix       # Power BI dashboard source
│   └── Customer_Churn_Dashboard.png        # Restored dashboard screenshot
├── screenshots/
│   ├── home-page.png                       # Redesigned home screenshot
│   ├── prediction-churn.png                # Real churn prediction output
│   └── prediction-stay.png                 # Real stay prediction output
├── images/                                 # Original archived app screenshots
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
├── render.yaml                             # Render blueprint (churnpulse-ml)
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
