import psutil


def get_memory_usage():
    """
    Returns memory usage details
    """
    memory = psutil.virtual_memory()

    memory_data = {
        "total_gb": round(memory.total / (1024 ** 3), 2),
        "used_gb": round(memory.used / (1024 ** 3), 2),
        "available_gb": round(memory.available / (1024 ** 3), 2),
        "percent": memory.percent
    }

    return memory_data


if __name__ == "__main__":
    mem = get_memory_usage()
    print("Memory Usage:")
    for k, v in mem.items():
        print(f"{k}: {v}")
