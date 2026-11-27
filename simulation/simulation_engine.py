from monitor.cpu_monitor import get_cpu_usage
from monitor.memory_monitor import get_memory_usage
from monitor.process_monitor import get_process_count

from features.feature_engineering import generate_features
from ml.predict import predict_load
from decision_engine.decision_logic import should_optimize

from simulation.static_os import static_os_decision
from simulation.optimization_simulator import simulate_optimization


def run_simulation():

    cpu = get_cpu_usage()
    memory = get_memory_usage()
    ram = memory["percent"]
    process_count = get_process_count()

    # STATIC OS
    static_result = static_os_decision(cpu, ram, process_count)

    # AI OS
    features = generate_features(cpu, memory)
    predicted_label, confidence = predict_load(features)

    ai_allowed = should_optimize(predicted_label, confidence, cpu, ram)

    # SIMULATION
    static_sim = None
    ai_sim = None

    if static_result["decision"] != "NO ACTION":
        static_sim = simulate_optimization(cpu, ram, static_result["decision"])

    if ai_allowed:
        ai_sim = simulate_optimization(cpu, ram, "BALANCED OPTIMIZATION")

    # OUTPUT
    print("\n" + "="*65)
    print("        STATIC OS  vs  AI OS (SIMULATION)")
    print("="*65)

    print(f"\nSYSTEM STATE → CPU: {cpu}% | RAM: {ram}% | PROC: {process_count}")

    print("\n" + "-"*65)
    print(f"{'STATIC OS':<30} | {'AI OS':<30}")
    print("-"*65)

    static_dec = static_result["decision"]
    ai_dec = "OPTIMIZE" if ai_allowed else "NO ACTION"

    print(f"{static_dec:<30} | {ai_dec:<30}")

    # Impact
    if static_sim:
        static_cpu = f"{static_sim['cpu_after']}%"
        static_ram = f"{static_sim['ram_after']}%"
    else:
        static_cpu = "-"
        static_ram = "-"

    if ai_sim:
        ai_cpu = f"{ai_sim['cpu_after']}%"
        ai_ram = f"{ai_sim['ram_after']}%"
    else:
        ai_cpu = "-"
        ai_ram = "-"

    print("-"*65)
    print(f"CPU After: {static_cpu:<18} | CPU After: {ai_cpu:<18}")
    print(f"RAM After: {static_ram:<18} | RAM After: {ai_ram:<18}")

    # AI Info
    print("-"*65)
    print(f"{' ':<30} | Prediction: {predicted_label}")
    print(f"{' ':<30} | Confidence: {round(confidence,2)}")

    # Reason
    if ai_allowed and static_result["decision"] != "NO ACTION":
        print(f"{' ':<30} | AI = SMART OPTIMIZATION")
    elif not ai_allowed and static_result["decision"] != "NO ACTION":
        print(f"{' ':<30} | AI AVOIDED UNNECESSARY OPTIMIZATION")
    else:
        print(f"{' ':<30} | System Stable")

    print("="*65 + "\n")