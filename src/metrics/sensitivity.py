import csv
import os

from src.optimize.multi_objective import evaluate_design


OUTPUT_DIR = "results"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "sensitivity_analysis.csv",
)


BASELINE_L1 = 0.190
BASELINE_L2 = 0.175
BASELINE_GAMMA = 2.0


def run_sensitivity():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    results = []

    # -----------------------------------------
    # Thigh length sensitivity
    # -----------------------------------------

    for l1 in [
        0.180,
        0.190,
        0.200,
        0.210,
        0.220,
    ]:

        l2 = BASELINE_L2

        result = evaluate_design(
            l1,
            l2,
            BASELINE_GAMMA,
        )

        results.append(
            {
                "parameter": "thigh_length",
                "value": l1,
                "l1": l1,
                "l2": l2,
                "gamma": BASELINE_GAMMA,
                "total_length": result["total_length"],
                "force_capability": result["force_capability"],
                "actuator_torque": result["actuator_torque"],
                "leg_mass": result["leg_mass"],
                "feasible": result["feasible"],
            }
        )

    # -----------------------------------------
    # Shank length sensitivity
    # -----------------------------------------

    for l2 in [
        0.150,
        0.160,
        0.170,
        0.175,
        0.180,
        0.190,
        0.200,
    ]:

        l1 = BASELINE_L1

        result = evaluate_design(
            l1,
            l2,
            BASELINE_GAMMA,
        )

        results.append(
            {
                "parameter": "shank_length",
                "value": l2,
                "l1": l1,
                "l2": l2,
                "gamma": BASELINE_GAMMA,
                "total_length": result["total_length"],
                "force_capability": result["force_capability"],
                "actuator_torque": result["actuator_torque"],
                "leg_mass": result["leg_mass"],
                "feasible": result["feasible"],
            }
        )

    # -----------------------------------------
    # Transmission ratio sensitivity
    # -----------------------------------------

    for gamma in [
        1.0,
        1.2,
        1.4,
        1.6,
        1.8,
        2.0,
    ]:

        result = evaluate_design(
            BASELINE_L1,
            BASELINE_L2,
            gamma,
        )

        results.append(
            {
                "parameter": "transmission_ratio",
                "value": gamma,
                "l1": BASELINE_L1,
                "l2": BASELINE_L2,
                "gamma": gamma,
                "total_length": result["total_length"],
                "force_capability": result["force_capability"],
                "actuator_torque": result["actuator_torque"],
                "leg_mass": result["leg_mass"],
                "feasible": result["feasible"],
            }
        )

    # -----------------------------------------
    # Save CSV
    # -----------------------------------------

    fields = [
        "parameter",
        "value",
        "l1",
        "l2",
        "gamma",
        "total_length",
        "force_capability",
        "actuator_torque",
        "leg_mass",
        "feasible",
    ]

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
        )

        writer.writeheader()
        writer.writerows(results)

    return results


if __name__ == "__main__":

    results = run_sensitivity()

    print("SENSITIVITY ANALYSIS")
    print("============================")

    for result in results:

        print(
            f"{result['parameter']:20s} "
            f"value={result['value']:.3f} "
            f"force={result['force_capability']:.4f} N "
            f"torque={result['actuator_torque']:.4f} Nm "
            f"mass={result['leg_mass']:.4f} kg "
            f"-> "
            f"{'PASS' if result['feasible'] else 'FAIL'}"
        )

    print("\nCSV saved to:")
    print(OUTPUT_FILE)

    print("\nSensitivity analysis: PASS")