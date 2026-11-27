import psutil


def get_process_count():
    """
    Returns number of running processes
    """
    return len(psutil.pids())


def top_cpu_processes(limit=5):
    """
    Returns top CPU consuming processes
    """
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
        try:
            processes.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    processes = sorted(processes, key=lambda x: x['cpu_percent'], reverse=True)
    return processes[:limit]


if __name__ == "__main__":
    print("Total Processes:", get_process_count())
    print("Top CPU Processes:")
    for p in top_cpu_processes():
        print(p)
