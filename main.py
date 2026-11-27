# main.py

import warnings
warnings.filterwarnings("ignore")

import datetime
import os
import logging
import time
import gc

from monitor.cpu_monitor import get_cpu_usage
from monitor.memory_monitor import get_memory_usage
from features.feature_engineering import generate_features
from ml.predict import predict_load
from decision_engine.decision_logic import should_optimize
from optimizer.cpu_optimizer import optimize_cpu
from optimizer.memory_optimizer import optimize_memory

# -----------------------------
# Logging configuration
# -----------------------------
logging.basicConfig(
    filename="logs/actions.log",
    level=logging.INFO,
    format="%(asctime)s - MAIN - %(message)s"
)

CHECK_INTERVAL = 5   # Faster refresh for better live feel


def main():

    cycle_count = 0

    print("AI-Driven OS Resource Manager started (LIVE MODE)...")
    print("Press CTRL + C to stop\n")

    try:
        while True:
            cycle_count += 1
            timestamp = datetime.datetime.now().strftime("%H:%M:%S")

            # Clear screen for clean live dashboard feel
            os.system('cls' if os.name == 'nt' else 'clear')

            print("=" * 60)
            print(f"AI OS - Live Monitoring Cycle #{cycle_count}")
            print(f"Timestamp: {timestamp}")
            print("=" * 60)

            # -----------------------------
            # STEP 1: MONITOR SYSTEM
            # -----------------------------
            cpu_usage = get_cpu_usage()
            memory_before = get_memory_usage()

            print("\nSYSTEM METRICS:")
            print(f"• CPU Usage            : {cpu_usage:.2f}%")
            print(f"• Memory Usage         : {memory_before['percent']:.2f}%")
            print(f"• Available Memory     : {memory_before['available_gb']:.2f} GB")
            print(f"• Total Memory         : {memory_before['total_gb']:.2f} GB")

            # -----------------------------
            # STEP 2: FEATURE ENGINEERING
            # -----------------------------
            features = generate_features(cpu_usage, memory_before)

            # -----------------------------
            # STEP 3: ML PREDICTION
            # -----------------------------
            predicted_label, confidence = predict_load(features)

            print("\nML ANALYSIS:")
            print(f"• Predicted State      : {predicted_label}")
            print(f"• Confidence Score     : {confidence:.2f}")

            logging.info(
                f"Prediction: {predicted_label}, Confidence: {confidence:.2f}"
            )

            # -----------------------------
            # STEP 4: DECISION ENGINE
            # -----------------------------
            allow_optimization = should_optimize(predicted_label, confidence)

            print("\nDECISION ENGINE:")
            print(f"• Optimization Allowed : {allow_optimization}")

            if allow_optimization:
                print("\nOPTIMIZATION ACTIONS:")
                print("• Adjusting background process priority...")
                optimize_cpu()

                print("• Triggering memory cleanup...")
                optimize_memory()

                gc.collect()  # Extra cleanup attempt

                # Measure memory after optimization
                memory_after = get_memory_usage()

                improvement = memory_before['percent'] - memory_after['percent']

                print("\nOPTIMIZATION RESULT:")
                print(f"• Memory Before        : {memory_before['percent']:.2f}%")
                print(f"• Memory After         : {memory_after['percent']:.2f}%")
                print(f"• Improvement          : {improvement:.2f}%")

                logging.info(
                    f"Optimization applied. Memory improved by {improvement:.2f}%"
                )

            else:
                print("\nOPTIMIZATION ACTIONS:")
                print("• No optimization performed (Safety Check Active).")
                logging.info("Optimization blocked by decision engine.")

            print("\n" + "=" * 60)
            time.sleep(CHECK_INTERVAL)

    except KeyboardInterrupt:
        print("\nAI OS stopped by user safely.")
        logging.info("AI OS stopped manually by user.")


if __name__ == "__main__":
    main()
