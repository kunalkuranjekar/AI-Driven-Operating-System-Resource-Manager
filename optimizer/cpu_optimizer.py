import os
import logging
import psutil

# Absolute log path fix
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_FILE = os.path.join(BASE_DIR, "logs", "actions.log")

os.makedirs(os.path.join(BASE_DIR, "logs"), exist_ok=True)

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - CPU_OPTIMIZER - %(message)s"
)


def optimize_cpu():
    """
    Reduce priority of high CPU background processes safely
    """
    for process in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            if process.info['cpu_percent'] > 10:
                p = psutil.Process(process.info['pid'])
                p.nice(psutil.BELOW_NORMAL_PRIORITY_CLASS)
                logging.info(f"Lowered priority: {process.info['name']}")
        except Exception:
            continue
