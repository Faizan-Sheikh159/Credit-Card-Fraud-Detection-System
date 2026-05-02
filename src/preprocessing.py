import os
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split


def clean_data(data):
    """
    Cleans dataset by removing duplicates and checking missing values.
    """

    print("\nMissing Values:")
    print(data.isnull().sum().sum())

    data = data.drop_duplicates()

    print("After removing duplicates:", data.shape)

    return data


def preprocess_data(data):
    """
    Scales Amount and Time columns, saves scaler and feature columns,
    and splits data into train/test sets.
    """

    os.makedirs("models", exist_ok=True)

    scaler = StandardScaler()

    data[["scaled_amount", "scaled_time"]] = scaler.fit_transform(
        data[["Amount", "Time"]]
    )

    data = data.drop(["Amount", "Time"], axis=1)

    X = data.drop("Class", axis=1)
    y = data["Class"]

    feature_columns = X.columns.tolist()

    joblib.dump(scaler, "models/scaler.pkl")
    joblib.dump(feature_columns, "models/feature_columns.pkl")

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    return X_train, X_test, y_train, y_test