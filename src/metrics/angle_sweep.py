"""
Generate angle-vs-torque sweep data.
"""

import csv
import os

from src.optimize.angle_optimization import (
    evaluate_angles,
)


OUTPUT_DIR = "results"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "angle_sweep_v2.csv",
)


def generate_angle_sweep():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    results = evaluate_angles()

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            [
                "Angle_deg",
                "Gravity_Torque_Nm",
                "Feasible",
            ]
        )

        for result in results:

            writer.writerow(
                [
                    result["angle"],
                    result["torque"],
                    result["feasible"],
                ]
            )

    return results


if __name__ == "__main__":

    results = generate_angle_sweep()

    print("ANGLE SWEEP")
    print("============================")

    for result in results:

        print(
            f"Angle = "
            f"{result['angle']:3d} deg "
            f"-> Torque = "
            f"{result['torque']:.4f} Nm "
            f"-> "
            f"{'PASS' if result['feasible'] else 'FAIL'}"
        )

    print("\nCSV saved to:")
    print(OUTPUT_FILE)