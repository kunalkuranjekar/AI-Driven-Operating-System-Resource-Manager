import psutil
import time


def get_cpu_usage(interval=1):
    """
    Returns total CPU usage percentage
    """
    cpu_percent = psutil.cpu_percent(interval=interval)
    return cpu_percent


def get_per_core_usage():
    """
    Returns CPU usage for each core
    """
    return psutil.cpu_percent(percpu=True)


if __name__ == "__main__":
    while True:
        cpu = get_cpu_usage()
        cores = get_per_core_usage()

        print(f"Total CPU Usage: {cpu}%")
        print(f"Per Core Usage: {cores}")
        print("-" * 40)

        time.sleep(1)
