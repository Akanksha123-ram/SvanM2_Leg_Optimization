import csv
import math
import os

import numpy as np

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
    TRANSMISSION_RATIO,
    PEAK_ACTUATOR_TORQUE,
)

from src.kinematics.forward_kinematics import (
    forward_kinematics,
)

from src.kinematics.jacobian import (
    calculate_jacobian,
)


OUTPUT_DIR = "results"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "workspace_force.csv",
)


# ---------------------------------------------------------
# Configuration
# ---------------------------------------------------------

Q1_MIN = math.radians(-90)
Q1_MAX = math.radians(90)

Q2_MIN = math.radians(-120)
Q2_MAX = math.radians(120)

ANGLE_STEP_DEG = 5

SINGULARITY_THRESHOLD = 1e-4


# ---------------------------------------------------------
# Joint torque limit
# ---------------------------------------------------------

JOINT_TORQUE_LIMIT = (
    PEAK_ACTUATOR_TORQUE
    * TRANSMISSION_RATIO
)


# ---------------------------------------------------------
# Jacobian helper
# ---------------------------------------------------------

def jacobian_array(q1, q2):
    return np.asarray(
        calculate_jacobian(
            q1,
            q2,
            THIGH_LENGTH,
            SHANK_LENGTH,
        ),
        dtype=float,
    )


# ---------------------------------------------------------
# Force capability in one direction
# ---------------------------------------------------------

def directional_force_capacity(
    q1,
    q2,
    direction,
):
    """
    Maximum positive foot force in a specified
    Cartesian direction.

    Parameters
    ----------
    direction : array-like
        2D unit direction [Fx, Fy]

    Returns
    -------
    float
        Maximum force magnitude [N]
    """

    J = jacobian_array(q1, q2)

    direction = np.asarray(
        direction,
        dtype=float,
    )

    norm = np.linalg.norm(direction)

    if norm == 0:
        raise ValueError(
            "Force direction cannot be zero."
        )

    direction = direction / norm

    # tau = J^T F
    torque_per_newton = J.T @ direction

    # If the selected direction produces almost
    # zero joint torque, force capacity is effectively
    # very large in the ideal mathematical model.
    if np.linalg.norm(torque_per_newton) < 1e-10:
        return float("inf")

    limits = []

    for value in torque_per_newton:

        if abs(value) > 1e-12:
            limits.append(
                JOINT_TORQUE_LIMIT / abs(value)
            )

    if not limits:
        return float("inf")

    return min(limits)


# ---------------------------------------------------------
# Worst directional force
# ---------------------------------------------------------

def worst_direction_force(
    q1,
    q2,
):
    """
    Evaluate force capability over eight representative
    Cartesian directions.
    """

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
        (1, 1),
        (1, -1),
        (-1, 1),
        (-1, -1),
    ]

    capacities = []

    for direction in directions:

        capacity = directional_force_capacity(
            q1,
            q2,
            direction,
        )

        if math.isfinite(capacity):
            capacities.append(capacity)

    if not capacities:
        return 0.0

    return min(capacities)


# ---------------------------------------------------------
# Workspace evaluation
# ---------------------------------------------------------

def evaluate_workspace():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    results = []

    q1_values = np.radians(
        np.arange(
            -90,
            90 + ANGLE_STEP_DEG,
            ANGLE_STEP_DEG,
        )
    )

    q2_values = np.radians(
        np.arange(
            -120,
            120 + ANGLE_STEP_DEG,
            ANGLE_STEP_DEG,
        )
    )

    for q1 in q1_values:

        for q2 in q2_values:

            x, y = forward_kinematics(
                q1,
                q2,
            )

            J = jacobian_array(
                q1,
                q2,
            )

            determinant = np.linalg.det(J)

            singular = (
                abs(determinant)
                < SINGULARITY_THRESHOLD
            )

            worst_force = (
                0.0
                if singular
                else worst_direction_force(
                    q1,
                    q2,
                )
            )

            usable = (
                not singular
                and worst_force >= 1.0
            )

            results.append(
                {
                    "q1_deg": math.degrees(q1),
                    "q2_deg": math.degrees(q2),
                    "x_m": x,
                    "y_m": y,
                    "jacobian_det": determinant,
                    "worst_force_N": worst_force,
                    "singular": singular,
                    "usable": usable,
                }
            )

    with open(
        OUTPUT_FILE,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys(),
        )

        writer.writeheader()
        writer.writerows(results)

    return results


# ---------------------------------------------------------
# Summary
# ---------------------------------------------------------

def summarize(results):

    total = len(results)

    usable = sum(
        1
        for result in results
        if result["usable"]
    )

    singular = sum(
        1
        for result in results
        if result["singular"]
    )

    forces = [
        result["worst_force_N"]
        for result in results
        if result["usable"]
    ]

    if forces:

        average_force = float(
            np.mean(forces)
        )

        minimum_force = float(
            np.min(forces)
        )

        maximum_force = float(
            np.max(forces)
        )

    else:

        average_force = 0.0
        minimum_force = 0.0
        maximum_force = 0.0

    return {
        "total_configurations": total,
        "usable_configurations": usable,
        "singular_configurations": singular,
        "usable_fraction": usable / total,
        "average_worst_force_N": average_force,
        "minimum_worst_force_N": minimum_force,
        "maximum_worst_force_N": maximum_force,
    }


if __name__ == "__main__":

    results = evaluate_workspace()

    summary = summarize(
        results
    )

    print(
        "FORCE CAPABILITY + WORKSPACE"
    )
    print("============================")

    print(
        "Transmission ratio:",
        TRANSMISSION_RATIO,
    )

    print(
        "Peak actuator torque:",
        PEAK_ACTUATOR_TORQUE,
        "Nm",
    )

    print(
        "Joint torque limit:",
        JOINT_TORQUE_LIMIT,
        "Nm",
    )

    print(
        "\nTotal configurations:",
        summary["total_configurations"],
    )

    print(
        "Singular configurations:",
        summary["singular_configurations"],
    )

    print(
        "Usable configurations:",
        summary["usable_configurations"],
    )

    print(
        "Usable fraction:",
        f"{100 * summary['usable_fraction']:.2f} %",
    )

    print(
        "\nWorst-direction force statistics:"
    )

    print(
        "Average:",
        f"{summary['average_worst_force_N']:.4f} N",
    )

    print(
        "Minimum:",
        f"{summary['minimum_worst_force_N']:.4f} N",
    )

    print(
        "Maximum:",
        f"{summary['maximum_worst_force_N']:.4f} N",
    )

    print(
        "\nCSV saved to:",
        OUTPUT_FILE,
    )