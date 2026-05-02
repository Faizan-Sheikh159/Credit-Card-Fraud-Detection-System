from flask import Flask, render_template, request
import pandas as pd
import joblib
import os

app = Flask(__name__)


DATA_PATH = "data/creditcard.csv"
MODEL_PATH = "models/fraud_model.pkl"
SCALER_PATH = "models/scaler.pkl"
FEATURE_COLUMNS_PATH = "models/feature_columns.pkl"


def load_dashboard_data():
    """
    Loads dataset and prepares dashboard analytics.
    """

    if not os.path.exists(DATA_PATH):
        return None

    data = pd.read_csv(DATA_PATH)

    total_transactions = len(data)
    fraud_transactions = int(data["Class"].sum())
    normal_transactions = total_transactions - fraud_transactions
    fraud_rate = round((fraud_transactions / total_transactions) * 100, 2)

    total_amount = round(data["Amount"].sum(), 2)
    avg_amount = round(data["Amount"].mean(), 2)
    max_amount = round(data["Amount"].max(), 2)

    fraud_data = data[data["Class"] == 1].copy()
    normal_data = data[data["Class"] == 0].copy()

    recent_frauds = fraud_data.tail(8).to_dict(orient="records")

    class_chart = {
        "labels": ["Normal", "Fraud"],
        "values": [normal_transactions, fraud_transactions]
    }

    amount_chart = {
        "normal_avg": round(normal_data["Amount"].mean(), 2),
        "fraud_avg": round(fraud_data["Amount"].mean(), 2) if len(fraud_data) > 0 else 0
    }

    risk_segments = {
        "low": int(len(data[data["Amount"] < data["Amount"].quantile(0.50)])),
        "medium": int(len(data[
            (data["Amount"] >= data["Amount"].quantile(0.50)) &
            (data["Amount"] < data["Amount"].quantile(0.90))
        ])),
        "high": int(len(data[data["Amount"] >= data["Amount"].quantile(0.90)]))
    }

    return {
        "total_transactions": total_transactions,
        "fraud_transactions": fraud_transactions,
        "normal_transactions": normal_transactions,
        "fraud_rate": fraud_rate,
        "total_amount": total_amount,
        "avg_amount": avg_amount,
        "max_amount": max_amount,
        "recent_frauds": recent_frauds,
        "class_chart": class_chart,
        "amount_chart": amount_chart,
        "risk_segments": risk_segments
    }


def predict_transaction(form_data):
    """
    Predicts whether a manually entered transaction is fraud or normal.
    """

    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)
    feature_columns = joblib.load(FEATURE_COLUMNS_PATH)

    time = float(form_data["Time"])
    amount = float(form_data["Amount"])

    input_data = pd.DataFrame([{
        "Time": time,
        "V1": float(form_data["V1"]),
        "V2": float(form_data["V2"]),
        "V3": float(form_data["V3"]),
        "V4": float(form_data["V4"]),
        "V5": float(form_data["V5"]),
        "Amount": amount
    }])

    scaled_values = scaler.transform(input_data[["Amount", "Time"]])

    input_data["scaled_amount"] = scaled_values[:, 0]
    input_data["scaled_time"] = scaled_values[:, 1]

    input_data = input_data.drop(["Amount", "Time"], axis=1)

    input_data = input_data[feature_columns]

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    probability_percentage = round(probability * 100, 2)

    if prediction == 1:
        result = "Fraud Transaction"
        status = "danger"
        message = "High-risk transaction detected. Immediate review recommended."
    else:
        result = "Legitimate Transaction"
        status = "safe"
        message = "Transaction appears normal based on learned patterns."

    return {
        "result": result,
        "status": status,
        "probability": probability_percentage,
        "message": message
    }


@app.route("/", methods=["GET", "POST"])
def index():
    dashboard_data = load_dashboard_data()
    prediction_result = None

    if request.method == "POST":
        if not os.path.exists(MODEL_PATH):
            prediction_result = {
                "result": "Model Not Found",
                "status": "danger",
                "probability": 0,
                "message": "Please run python main.py first to train and save the model."
            }
        else:
            prediction_result = predict_transaction(request.form)

    return render_template(
        "index.html",
        data=dashboard_data,
        prediction=prediction_result
    )


if __name__ == "__main__":
    app.run(debug=True)