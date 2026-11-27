import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Paths
DATA_FILE = "ml/labeled_data.csv"
MODEL_DIR = "ml/models"
MODEL_PATH = os.path.join(MODEL_DIR, "load_classifier.pkl")

# Features to use for training
FEATURE_COLUMNS = [
    "cpu_avg_5",
    "cpu_trend",
    "ram_usage_ratio",
    "ram_pressure",
    "process_spike"
]

TARGET_COLUMN = "label"


def train_model():
    if not os.path.exists(DATA_FILE):
        print("❌ Labeled data not found:", DATA_FILE)
        return

    # Load data
    df = pd.read_csv(DATA_FILE)

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # Create model
    model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    # Train model
    model.fit(X_train, y_train)

    # Evaluate
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)

    print("✅ Model training completed")
    print(f"🎯 Accuracy: {accuracy:.2f}")
    print("\n📊 Classification Report:")
    print(classification_report(y_test, y_pred))

    # Save model
    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    print("💾 Model saved at:", MODEL_PATH)


if __name__ == "__main__":
    train_model()
