from src.data_loader import load_data
from src.preprocessing import clean_data, preprocess_data
from src.model import balance_data, train_model
from src.evaluate import evaluate_model
from src.visualize import (
    plot_class_distribution,
    plot_confusion_matrix,
    plot_precision_recall_curve,
    plot_feature_importance
)
from src.simulation import save_predictions, generate_fraud_alerts


def main():
    file_path = "data/creditcard.csv"

    data = load_data(file_path)

    if data is None:
        return

    print("\nDataset Preview:")
    print(data.head())

    data = clean_data(data)

    plot_class_distribution(data)

    X_train, X_test, y_train, y_test = preprocess_data(data)

    X_train_balanced, y_train_balanced = balance_data(X_train, y_train)

    model = train_model(X_train_balanced, y_train_balanced)

    y_pred = evaluate_model(model, X_test, y_test)

    plot_confusion_matrix(y_test, y_pred)
    plot_precision_recall_curve(model, X_test, y_test)
    plot_feature_importance(model, X_train)

    results = save_predictions(X_test, y_test, y_pred)

    generate_fraud_alerts(results)

    print("\nProject executed successfully.")
    print("Check images/ and outputs/ folders.")


if __name__ == "__main__":
    main()