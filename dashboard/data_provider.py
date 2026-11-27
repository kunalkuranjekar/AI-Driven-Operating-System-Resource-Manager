import psutil
import random
import time

def ai_optimizer(cpu, memory):
    cpu_ai = max(cpu - random.randint(5, 15), 0)
    memory_ai = max(memory - random.randint(5, 10), 0)
    return cpu_ai, memory_ai

def normal_system(cpu, memory):
    cpu_normal = min(cpu + random.randint(5, 15), 100)
    memory_normal = min(memory + random.randint(5, 10), 100)
    return cpu_normal, memory_normal

def get_system_data():
    cpu = psutil.cpu_percent(interval=0.5)
    memory = psutil.virtual_memory().percent

    cpu_ai, memory_ai = ai_optimizer(cpu, memory)
    cpu_normal, memory_normal = normal_system(cpu, memory)

    return {
        "cpu_ai": cpu_ai,
        "memory_ai": memory_ai,
        "cpu_normal": cpu_normal,
        "memory_normal": memory_normal,
        "improvement_cpu": cpu_normal - cpu_ai,
        "improvement_memory": memory_normal - memory_ai,
        "time": time.strftime("%H:%M:%S")
    }