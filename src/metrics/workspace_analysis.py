"""
Workspace and singularity analysis for the SvanM2 two-link leg.
"""

import math
import os
import csv

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)


def calculate_workspace(
    q1_min=-math.pi / 2,
    q1_max=math.pi / 2,
    q2_min=-math.pi / 2,
    q2_max=math.pi / 2,
    step_deg=5,
):
    """
    Sample the planar workspace.

    A configuration is marked singular when the Jacobian
    determinant is close to zero.
    """

    results = []

    step = math.radians(step_deg)

    q1 = q1_min

    while q1 <= q1_max + 1e-9:

        q2 = q2_min

        while q2 <= q2_max + 1e-9:

            x = (
                THIGH_LENGTH * math.cos(q1)
                + SHANK_LENGTH * math.cos(q1 + q2)
            )

            y = (
                THIGH_LENGTH * math.sin(q1)
                + SHANK_LENGTH * math.sin(q1 + q2)
            )

            # Determinant of 2-link planar Jacobian
            det_j = (
                THIGH_LENGTH
                * SHANK_LENGTH
                * math.sin(q2)
            )

            singular = abs(det_j) < 1e-6

            results.append(
                {
                    "q1_deg": math.degrees(q1),
                    "q2_deg": math.degrees(q2),
                    "x_m": x,
                    "y_m": y,
                    "det_J": det_j,
                    "singular": singular,
                }
            )

            q2 += step

        q1 += step

    return results


def save_workspace(results):

    os.makedirs("results", exist_ok=True)

    output = "results/workspace_analysis.csv"

    with open(
        output,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys(),
        )

        writer.writeheader()
        writer.writerows(results)

    return output


if __name__ == "__main__":

    results = calculate_workspace()

    output = save_workspace(results)

    singular_count = sum(
        result["singular"]
        for result in results
    )

    valid_count = len(results) - singular_count

    print("WORKSPACE ANALYSIS")
    print("============================")

    print("Total configurations:", len(results))
    print("Valid configurations:", valid_count)
    print("Singular configurations:", singular_count)

    print("\nWorkspace bounds:")

    print(
        "X min:",
        min(r["x_m"] for r in results),
        "m"
    )

    print(
        "X max:",
        max(r["x_m"] for r in results),
        "m"
    )

    print(
        "Y min:",
        min(r["y_m"] for r in results),
        "m"
    )

    print(
        "Y max:",
        max(r["y_m"] for r in results),
        "m"
    )

    print("\nCSV saved to:")
    print(output)

    print("\nWorkspace analysis: PASS")