def simulate_optimization(cpu, ram, decision):

    cpu_after = cpu
    ram_after = ram
    impact = []

    # MEMORY OPTIMIZATION
    if "MEMORY" in decision:
        reduction = ram * 0.10
        ram_after = ram - reduction
        impact.append(f"Memory reduced by {round(reduction,2)}%")

    # CPU OPTIMIZATION
    if "CPU" in decision:
        reduction = cpu * 0.12
        cpu_after = cpu - reduction
        impact.append(f"CPU reduced by {round(reduction,2)}%")

    # BALANCED OPTIMIZATION (AI)
    if "BALANCED" in decision:
        cpu_after = cpu - (cpu * 0.10)
        ram_after = ram - (ram * 0.08)
        impact.append("Balanced optimization applied")

    # Safety limits
    cpu_after = max(cpu_after, 5)
    ram_after = max(ram_after, 10)

    return {
        "cpu_after": round(cpu_after, 2),
        "ram_after": round(ram_after, 2),
        "impact": impact
    }