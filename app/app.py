import json
import os
from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, render_template, request
from sklearn.preprocessing import OneHotEncoder

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR.parent / "model"

model = joblib.load(MODEL_DIR / "prediction_model.pkl")
scaler = joblib.load(MODEL_DIR / "scaler.pkl")
encoders = joblib.load(MODEL_DIR / "encoders.pkl")
feature_columns = joblib.load(MODEL_DIR / "feature_columns.pkl")

META_PATH = MODEL_DIR / "model_meta.json"
if META_PATH.exists():
    with open(META_PATH, "r", encoding="utf-8") as f:
        MODEL_META = json.load(f)
    THRESHOLD = float(MODEL_META.get("threshold", 0.5))
else:
    MODEL_META = {"selected_model": "Logistic Regression", "threshold": 0.5}
    THRESHOLD = 0.5

CATEGORICAL_COLUMNS = [
    "customer_segment",
    "contract_type",
    "payment_method",
    "auto_payment",
    "online_security",
    "tech_support",
    "discount_received",
]

NUMERIC_FIELDS = [
    "age",
    "tenure_months",
    "monthly_charges",
    "avg_monthly_usage_gb",
    "num_logins_last_month",
    "support_tickets_last_6_months",
    "late_payments_last_year",
    "customer_satisfaction",
    "discount_percent",
    "complaints_last_year",
    "last_interaction_days",
    "marketing_emails_opened",
    "cross_sell_products",
]


def prepare_and_predict(data):
    input_data = {}
    for col in NUMERIC_FIELDS:
        raw = data.get(col)
        if raw is None or str(raw).strip() == "":
            raise ValueError(f"Missing numeric value for '{col}'.")
        val = float(raw)
        if val < 0:
            raise ValueError(f"'{col}' cannot be negative.")
        input_data[col] = val

    for col in CATEGORICAL_COLUMNS:
        raw = str(data.get(col, "")).strip()
        if not raw:
            raise ValueError(f"Please select a value for '{col}'.")
        input_data[col] = raw

    input_df = pd.DataFrame([input_data])

    for col in CATEGORICAL_COLUMNS:
        encoder = encoders[col]
        if isinstance(encoder, OneHotEncoder):
            encoded = encoder.transform(input_df[[col]])
            encoded_df = pd.DataFrame(
                encoded,
                columns=encoder.get_feature_names_out([col]),
                index=input_df.index,
            )
            input_df = pd.concat([input_df.drop(columns=[col]), encoded_df], axis=1)
        else:
            input_df[col] = encoder.transform(input_df[col])

    input_df = input_df.reindex(columns=feature_columns, fill_value=0)
    input_scaled = scaler.transform(input_df)

    churn_prob = float(model.predict_proba(input_scaled)[0][1])
    is_churn = int(churn_prob >= THRESHOLD)
    prob_pct = round(churn_prob * 100, 2)

    if is_churn or prob_pct >= 65:
        risk_level = "High"
    elif prob_pct >= 35:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    return {
        "prediction": "Customer is likely to Churn" if is_churn else "Customer is likely to Stay",
        "is_churn": is_churn,
        "probability": prob_pct,
        "threshold": round(THRESHOLD * 100, 2),
        "risk_level": risk_level,
        "model_name": MODEL_META.get("selected_model", "Logistic Regression"),
    }


@app.route("/")
def home():
    return render_template("index.html", form={}, model_meta=MODEL_META)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "model_loaded": True, "threshold": round(THRESHOLD, 4)})


@app.route("/predict", methods=["POST"])
def predict():
    if request.is_json:
        try:
            payload = request.get_json(silent=True) or {}
            return jsonify(prepare_and_predict(payload))
        except Exception as exc:
            return jsonify({"error": f"Invalid input: {exc}"}), 400

    try:
        res = prepare_and_predict(request.form)
        return render_template(
            "index.html",
            form=request.form,
            model_meta=MODEL_META,
            prediction=res["prediction"],
            probability=res["probability"],
            risk_level=res["risk_level"],
            threshold=res["threshold"],
            result_class="churn" if res["is_churn"] else "no-churn",
        )
    except Exception as exc:
        return render_template(
            "index.html",
            form=request.form,
            model_meta=MODEL_META,
            error=str(exc),
        )


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=os.environ.get("FLASK_DEBUG", "0") == "1")
