from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import SMOTE
import joblib
import os


def balance_data(X_train, y_train):
    """
    Handles class imbalance using SMOTE safely.
    """

    fraud_count = y_train.value_counts().get(1, 0)

    if fraud_count < 6:
        print("\nVery few fraud samples found. Skipping SMOTE.")
        return X_train, y_train

    smote = SMOTE(random_state=42, k_neighbors=3)

    X_train_balanced, y_train_balanced = smote.fit_resample(X_train, y_train)

    print("\nBefore SMOTE:")
    print(y_train.value_counts())

    print("\nAfter SMOTE:")
    print(y_train_balanced.value_counts())

    return X_train_balanced, y_train_balanced


def train_model(X_train, y_train):
    """
    Trains a Random Forest model.
    """

    model = RandomForestClassifier(
        n_estimators=150,
        random_state=42,
        class_weight="balanced",
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    os.makedirs("models", exist_ok=True)

    joblib.dump(model, "models/fraud_model.pkl")

    print("\nModel trained and saved successfully.")

    return model