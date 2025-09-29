import pandas as pd
import os

def load_dataset(uploaded_file):
    """Load dataset from a Streamlit UploadedFile object."""
    if uploaded_file is None:
        return None

    ext = os.path.splitext(uploaded_file.name)[1].lower()

    if ext == ".csv":
        return pd.read_csv(uploaded_file)

    elif ext in [".xls", ".xlsx"]:
        return pd.read_excel(uploaded_file)

    elif ext == ".json":
        return pd.read_json(uploaded_file)

    else:
        raise ValueError(f"Unsupported file format: {ext}")


def dataset_summary(df: pd.DataFrame) -> dict:
    """Return a quick summary of the dataset."""
    if df is None or df.empty:
        return {"rows": 0, "columns": 0, "missing_values": 0}

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(df.isnull().sum().sum()),
        "columns_list": list(df.columns)
    }
