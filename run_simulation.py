from simulation.simulation_engine import run_simulation
import time

print("Simulation started (Press CTRL + C to stop)\n")

try:
    while True:
        run_simulation()
        time.sleep(5)

except KeyboardInterrupt:
    print("\nSimulation stopped safely.")