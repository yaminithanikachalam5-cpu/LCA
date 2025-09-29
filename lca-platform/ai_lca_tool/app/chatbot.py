import pandas as pd

# Global variable to store dataset for chatbot
_dataset = None


def set_dataset(df: pd.DataFrame):
    """Store dataset in chatbot memory."""
    global _dataset
    _dataset = df


def get_response(user_input: str) -> str:
    """Return chatbot response based on user input and dataset."""
    global _dataset

    if _dataset is None:
        return "📂 Please upload a dataset first."

    user_input = user_input.lower()

    # Example Q&A logic
    if "shape" in user_input or "size" in user_input:
        return f"The dataset has {_dataset.shape[0]} rows and {_dataset.shape[1]} columns."

    if "columns" in user_input:
        return f"The dataset contains these columns: {', '.join(_dataset.columns)}."

    if "missing" in user_input or "null" in user_input:
        missing = _dataset.isnull().sum().sum()
        return f"There are {missing} missing values in the dataset."

    if "summary" in user_input or "describe" in user_input:
        return str(_dataset.describe())

    return "🤖 I don’t have an answer for that yet, but I’m learning!"
