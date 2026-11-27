# features/feature_engineering.py

import numpy as np

# -----------------------------
# LIVE FEATURE GENERATION
# -----------------------------
def generate_features(cpu_usage, memory_usage):
    """
    Generate features from LIVE system metrics.

    Inputs:
    - cpu_usage: float (CPU %)
    - memory_usage: dict returned by memory_monitor

    Output:
    - feature list (same order as training)
    """

    cpu_avg_5 = cpu_usage                  # live snapshot
    cpu_trend = 0                          # placeholder (single run)
    ram_usage_ratio = memory_usage["percent"] / 100
    ram_pressure = 1 if memory_usage["percent"] > 75 else 0
    process_spike = 0                      # safe default

    return [
        cpu_avg_5,
        cpu_trend,
        ram_usage_ratio,
        ram_pressure,
        process_spike
    ]


# -----------------------------
# CSV-BASED FEATURE LOGIC (OPTIONAL)
# -----------------------------
def generate_features_from_csv(df):
    """
    Used during offline training only.
    """

    df["cpu_avg_5"] = df["cpu_usage"].rolling(window=5).mean()
    df["cpu_trend"] = df["cpu_usage"].diff()
    df["ram_usage_ratio"] = df["ram_used"] / df["ram_total"]
    df["ram_pressure"] = (df["ram_usage_ratio"] > 0.75).astype(int)
    df["process_spike"] = (df["process_count"].diff() > 5).astype(int)

    return df
