import os
import logging
import gc

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_FILE = os.path.join(BASE_DIR, "logs", "actions.log")

os.makedirs(os.path.join(BASE_DIR, "logs"), exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - MEMORY_OPTIMIZER - %(message)s"
)


def optimize_memory():
    """
    Trigger garbage collection safely
    """
    gc.collect()
    logging.info("Memory optimization: Garbage collection triggered")
