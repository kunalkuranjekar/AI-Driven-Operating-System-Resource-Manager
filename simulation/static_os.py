def static_os_decision(cpu, ram, process_count=None):

    decision = "NO ACTION"
    reason = []

    # -----------------------------
    # 1. MEMORY PRESSURE (Weighted)
    # -----------------------------
    pressure = (ram * 0.7) + (cpu * 0.3)

    # -----------------------------
    # 2. ADAPTIVE RAM THRESHOLD
    # -----------------------------
    adaptive_ram_threshold = 75 + (cpu * 0.1)

    # -----------------------------
    # 3. CRITICAL MEMORY PRESSURE
    # -----------------------------
    if ram >= 90 or pressure > 85:
        decision = "AGGRESSIVE MEMORY OPTIMIZATION"
        reason.append(f"Critical memory pressure ({round(pressure,2)})")

    # -----------------------------
    # 4. HIGH MEMORY PRESSURE
    # -----------------------------
    elif ram > adaptive_ram_threshold:
        decision = "MEMORY OPTIMIZATION"
        reason.append(f"Adaptive RAM threshold crossed ({round(adaptive_ram_threshold,2)})")

    # -----------------------------
    # 5. CPU OVERLOAD
    # -----------------------------
    if cpu >= 85:
        decision = "CPU THROTTLING"
        reason.append("High CPU usage (>85%)")

    # -----------------------------
    # 6. COMBINED LOAD CONDITION
    # -----------------------------
    if cpu > 75 and ram > 75:
        decision = "BALANCED OPTIMIZATION"
        reason.append("Combined CPU and RAM pressure")

    # -----------------------------
    # 7. PROCESS OVERLOAD
    # -----------------------------
    if process_count is not None and process_count > 250:
        decision = "PROCESS CLEANUP"
        reason.append("Too many processes running")

    return {
        "decision": decision,
        "reason": reason,
        "pressure": round(pressure, 2),
        "adaptive_threshold": round(adaptive_ram_threshold, 2)
    }