import pandas as pd


def load_data(file_path):
    """
    Loads the credit card fraud dataset.
    """
    try:
        data = pd.read_csv(file_path)
        print("Dataset loaded successfully.")
        print("Dataset shape:", data.shape)
        return data

    except FileNotFoundError:
        print("Error: Dataset file not found.")
        print("Please place creditcard.csv inside the data folder.")
        return None