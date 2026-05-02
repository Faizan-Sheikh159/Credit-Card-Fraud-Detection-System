import os
import pandas as pd


def save_predictions(X_test, y_test, y_pred):
    """
    Saves prediction results.
    """
    os.makedirs("outputs", exist_ok=True)

    results = X_test.copy()
    results["Actual"] = y_test.values
    results["Predicted"] = y_pred

    results.to_csv("outputs/predictions.csv", index=False)

    print("\nPredictions saved to outputs/predictions.csv")

    return results


def generate_fraud_alerts(results):
    """
    Simulates fraud alert generation.
    """
    fraud_alerts = results[results["Predicted"] == 1]

    fraud_alerts.to_csv("outputs/fraud_alerts.csv", index=False)

    print("Fraud alerts saved to outputs/fraud_alerts.csv")
    print("Total fraud alerts generated:", len(fraud_alerts))

    return fraud_alerts