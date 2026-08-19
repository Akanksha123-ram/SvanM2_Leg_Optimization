import csv

from parameters import PEAK_ACTUATOR_TORQUE


input_file = "results/angle_sweep.csv"


results = []


with open(input_file, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        angle = float(row["Angle_deg"])
        torque = float(row["Gravity_Torque_Nm"])

        # Check actuator feasibility
        feasible = abs(torque) <= PEAK_ACTUATOR_TORQUE

        results.append({
            "angle": angle,
            "torque": torque,
            "feasible": feasible
        })


# Keep only feasible configurations
feasible_results = [
    result
    for result in results
    if result["feasible"]
]


print("Optimization Analysis")
print("--------------------------------")


if not feasible_results:

    print("No feasible configuration found.")

else:

    # Select the feasible configuration
    # requiring the minimum absolute torque.
    best_result = min(
        feasible_results,
        key=lambda result: abs(result["torque"])
    )

    print(
        f"Best angle = "
        f"{best_result['angle']:.0f} degrees"
    )

    print(
        f"Required torque = "
        f"{best_result['torque']:.4f} Nm"
    )

    print(
        f"Actuator limit = "
        f"{PEAK_ACTUATOR_TORQUE:.2f} Nm"
    )

    print("Feasibility = PASS")