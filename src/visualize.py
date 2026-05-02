import os
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, precision_recall_curve


def create_images_folder():
    os.makedirs("images", exist_ok=True)


def plot_class_distribution(data):
    create_images_folder()

    plt.figure(figsize=(7, 5))
    sns.countplot(x="Class", data=data)
    plt.title("Class Distribution: Normal vs Fraud")
    plt.xlabel("Class")
    plt.ylabel("Count")
    plt.xticks([0, 1], ["Normal", "Fraud"])
    plt.tight_layout()
    plt.savefig("images/class_distribution.png")
    plt.close()


def plot_confusion_matrix(y_test, y_pred):
    create_images_folder()

    cm = confusion_matrix(y_test, y_pred)

    plt.figure(figsize=(6, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Normal", "Fraud"],
        yticklabels=["Normal", "Fraud"]
    )

    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.savefig("images/confusion_matrix.png")
    plt.close()


def plot_precision_recall_curve(model, X_test, y_test):
    create_images_folder()

    y_scores = model.predict_proba(X_test)[:, 1]

    precision, recall, thresholds = precision_recall_curve(y_test, y_scores)

    plt.figure(figsize=(7, 5))
    plt.plot(recall, precision)
    plt.title("Precision-Recall Curve")
    plt.xlabel("Recall")
    plt.ylabel("Precision")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("images/precision_recall_curve.png")
    plt.close()


def plot_feature_importance(model, X_train):
    create_images_folder()

    importances = model.feature_importances_
    feature_names = X_train.columns

    feature_df = list(zip(feature_names, importances))
    feature_df = sorted(feature_df, key=lambda x: x[1], reverse=True)[:10]

    features = [item[0] for item in feature_df]
    scores = [item[1] for item in feature_df]

    plt.figure(figsize=(8, 5))
    sns.barplot(x=scores, y=features)
    plt.title("Top 10 Important Features")
    plt.xlabel("Importance Score")
    plt.ylabel("Features")
    plt.tight_layout()
    plt.savefig("images/feature_importance.png")
    plt.close()