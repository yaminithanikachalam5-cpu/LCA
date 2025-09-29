"""
Lightweight LCA calculator module with AI gap-filling + visualization.
"""

import numpy as np
import pandas as pd
import joblib
import os
import matplotlib.pyplot as plt
import io
import base64

from utils import helpers
 # adjust import if needed

MODEL_PATH = os.path.join(os.path.dirname(__file__), "..", "models", "ai_gap_filling_model.pkl")


# ----------------------------
# Model handling
# ----------------------------
def load_model(path=MODEL_PATH):
    if os.path.exists(path):
        try:
            return joblib.load(path)
        except Exception:
            return None
    return None


# ----------------------------
# Data preparation
# ----------------------------
def fill_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing numeric values:
      - Try AI model (if available)
      - Fallback: simple mean imputation
    """
    model = load_model()
    numeric = df.select_dtypes(include=[np.number])

    if numeric.isnull().values.any():
        if model is not None:
            try:
                missing_mask = numeric.isnull().any(axis=1)
                if missing_mask.any():
                    preds = model.predict(numeric.fillna(0))
                    df.loc[missing_mask, "Predicted_Fill"] = preds[missing_mask]
                    for col in numeric.columns:
                        df[col] = df[col].fillna(df["Predicted_Fill"])
                    df = df.drop(columns=["Predicted_Fill"], errors="ignore")
            except Exception:
                df = df.fillna(numeric.mean())
        else:
            df = df.fillna(numeric.mean())
    return df


# ----------------------------
# Main LCA calculation
# ----------------------------
def calculate_lca(df: pd.DataFrame) -> dict:
    """
    Simple LCA aggregator:
      - sums, means, normalized means
      - simple score
    """
    if df.empty:
        raise ValueError("Input dataframe is empty")

    df = fill_missing(df)
    numeric = df.select_dtypes(include=[np.number])
    if numeric.shape[1] == 0:
        raise ValueError("No numeric columns found for LCA calculation")

    sums = numeric.sum(axis=0).to_dict()
    means = numeric.mean(axis=0).to_dict()

    # Normalize
    max_vals = numeric.max(axis=0).replace(0, 1)
    normalized = (numeric.mean(axis=0) / max_vals).to_dict()

    # Simple score
    weights = {col: 1.0 for col in numeric.columns}
    score = sum(normalized[col] * weights.get(col, 1.0) for col in normalized)

    return {
        "sums": sums,
        "means": means,
        "normalized_means": normalized,
        "score": float(score),
    }


def calculate_example() -> dict:
    data = {
        "GWP_kgCO2e": [10.0, 12.5, None],
        "Energy_MJ": [50.0, None, 60.0],
    }
    df = pd.DataFrame(data)
    return calculate_lca(df)


# ----------------------------
# Visualization
# ----------------------------
def plot_lca_results(results: dict) -> dict:
    """
    Create bar charts for LCA results.
    Returns dict of {chart_name: base64_image}.
    """
    charts = {}
    plot_data = {
        "sums": results.get("sums", {}),
        "means": results.get("means", {}),
        "normalized_means": results.get("normalized_means", {}),
    }

    for key, data in plot_data.items():
        if not data:
            continue

        fig, ax = plt.subplots(figsize=(6, 4))
        ax.bar(data.keys(), data.values(), color="seagreen")
        ax.set_title(f"LCA {key.capitalize()}")
        ax.set_ylabel("Value")
        ax.set_xticklabels(data.keys(), rotation=45, ha="right")

        buf = io.BytesIO()
        fig.tight_layout()
        fig.savefig(buf, format="png")
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode("utf-8")
        charts[key] = f"data:image/png;base64,{img_base64}"
        plt.close(fig)

    return charts
