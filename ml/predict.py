import os
import joblib
import pandas as pd

# -----------------------------------------
# Absolute path fix (works from anywhere)
# -----------------------------------------
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
MODEL_PATH = os.path.join(BASE_DIR, "ml", "models", "load_classifier.pkl")

# Same feature columns used in training
FEATURE_COLUMNS = [
    "cpu_avg_5",
    "cpu_trend",
    "ram_usage_ratio",
    "ram_pressure",
    "process_spike"
]


def predict_load(features_dict):

    # Check model existence
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Model not found")

    # Load model
    model = joblib.load(MODEL_PATH)

    # Convert features to DataFrame
    df = pd.DataFrame([features_dict], columns=FEATURE_COLUMNS)

    # Prediction
    prediction = model.predict(df)[0]
    probabilities = model.predict_proba(df)[0]

    confidence = max(probabilities)

    label = "HIGH" if prediction == 1 else "NORMAL"

    return label, confidence
