import pandas as pd
import os

# Input feature file
INPUT_FILE = "data/processed/featured_system_usage.csv"

# Output labeled file
OUTPUT_FILE = "ml/labeled_data.csv"

# Thresholds (you can tune later)
CPU_THRESHOLD = 75        # percent
RAM_PRESSURE_FLAG = 1    # already 0 or 1


def create_labels():
    if not os.path.exists(INPUT_FILE):
        print("❌ Feature file not found:", INPUT_FILE)
        return

    # Read feature data
    df = pd.read_csv(INPUT_FILE)

    # Create label column
    # 1 = HIGH LOAD
    # 0 = NORMAL LOAD
    df["label"] = df.apply(
        lambda row: 1
        if (row["cpu_avg_5"] > CPU_THRESHOLD or row["ram_pressure"] == RAM_PRESSURE_FLAG)
        else 0,
        axis=1
    )

    # Save labeled dataset
    df.to_csv(OUTPUT_FILE, index=False)

    print("✅ Label creation completed")
    print("📁 Labeled data saved at:", OUTPUT_FILE)
    print("📊 Label distribution:")
    print(df["label"].value_counts())


if __name__ == "__main__":
    create_labels()
