import joblib
import os

# Path to the models directory
MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models")

# Load the trained circularity model
circularity_model = joblib.load(os.path.join(MODEL_DIR, "circularity_model.pkl"))

def calculate_circularity(features) -> float:
    """
    Calculate circularity score using the trained ML model.
    Expects 'features' to be a list or array of input values.
    """
    try:
        score = circularity_model.predict([features])[0]
        return float(score)
    except Exception as e:
        print(f"⚠️ Circularity model error: {e}")
        return None
