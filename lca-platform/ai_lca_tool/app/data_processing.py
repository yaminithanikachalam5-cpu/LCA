import pandas as pd
import joblib
import os

# Path to the models directory
MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

# Load the trained gap-filling model
gap_filling_model = joblib.load(os.path.join(MODEL_DIR, "ai_gap_filling_model.pkl"))

def fill_missing_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing values in the dataframe using the trained ML model.
    - Keeps existing (old) data intact.
    - Uses the model to predict values where data is missing.
    """

    df_filled = df.copy()

    # Identify columns with missing values
    missing_cols = [col for col in df.columns if df[col].isnull().any()]

    if not missing_cols:
        print("✅ No missing values found. Nothing to fill.")
        return df_filled

    for col in missing_cols:
        # Use other columns as features to predict this column
        features = df_filled.drop(columns=[col])

        # Only predict rows where the column is missing
        missing_mask = df_filled[col].isnull()

        if missing_mask.sum() == 0:
            continue

        try:
            # Predict using the trained model
            predictions = gap_filling_model.predict(features[missing_mask])
            df_filled.loc[missing_mask, col] = predictions
            print(f"🔄 Filled {missing_mask.sum()} missing values in '{col}'")

        except Exception as e:
            print(f"⚠️ Could not fill missing values in '{col}': {e}")

    return df_filled
