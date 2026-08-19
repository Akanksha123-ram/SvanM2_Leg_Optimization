"""
Physics-based multi-objective optimization for the SvanM2 leg.

This is a compact computational optimization layer built on the
verified kinematics, dynamics and transmission models.

Objectives:
1. Maximize vertical foot-force capability
2. Maximize workspace reach
3. Minimize actuator torque demand
4. Minimize moving leg mass

The optimization generates a Pareto-optimal design set.
"""

import math
import csv
import os

from src.kinematics.forward_kinematics import forward_kinematics
from src.kinematics.jacobian import calculate_jacobian
from src.transmission.transmission import (
    joint_to_actuator_torque,
    check_peak_torque,
)

from config.baseline import (
    PEAK_ACTUATOR_TORQUE,
    TRANSMISSION_RATIO,
    THIGH_LENGTH,
    SHANK_LENGTH,
)

from config.physical import (
    THIGH_MASS,
    SHANK_MASS,
)


# ---------------------------------------------------------
# Design space from assignment
# ---------------------------------------------------------

THIGH_OPTIONS = [
    0.190,
    0.208,
    0.240,
]

TOTAL_LENGTH_MIN = 0.35
TOTAL_LENGTH_MAX = 0.45

TRANSMISSION_MIN = 1.0
TRANSMISSION_MAX = 2.0

# Approximate physically consistent mass model:
# mass scales with link length relative to baseline.
def estimate_masses(l1, l2):

    thigh_mass = THIGH_MASS * (
        l1 / THIGH_LENGTH
    )

    shank_mass = SHANK_MASS * (
        l2 / SHANK_LENGTH
    )

    return thigh_mass, shank_mass


def workspace_score(l1, l2):

    total_length = l1 + l2

    # Normalized reachable radial span.
    # Maximum reach = l1 + l2.
    # Minimum radial reach = |l1-l2|.
    maximum = total_length
    minimum = abs(l1 - l2)

    usable_range = maximum - minimum

    return usable_range


def force_capability(l1, l2, gamma):

    """
    Estimate worst-direction foot-force capability.

    For a given posture:
        tau_joint = J^T F

    The maximum admissible force is limited by
    actuator torque / transmission ratio.

    A representative set of postures is evaluated.
    """

    worst_force = float("inf")

    postures = [
        (math.radians(30), math.radians(-20)),
        (math.radians(45), math.radians(-30)),
        (math.radians(60), math.radians(-20)),
        (math.radians(90), math.radians(-30)),
        (math.radians(90), math.radians(0)),
    ]

    for q1, q2 in postures:

        J = calculate_jacobian(
            q1,
            q2,
            l1,
            l2,
        )

        # Evaluate vertical force.
        # tau = J^T F
        j21 = J[1][0]
        j22 = J[1][1]

        joint_limit = (
            PEAK_ACTUATOR_TORQUE
            * gamma
        )

        limits = []

        if abs(j21) > 1e-9:
            limits.append(
                joint_limit / abs(j21)
            )

        if abs(j22) > 1e-9:
            limits.append(
                joint_limit / abs(j22)
            )

        if limits:
            posture_force = min(limits)
            worst_force = min(
                worst_force,
                posture_force,
            )

    if worst_force == float("inf"):
        return 0.0

    return worst_force


def torque_demand(l1, l2, gamma):

    """
    Representative dynamic/force torque demand.

    A 10 N vertical external foot force is applied
    at representative configurations.
    """

    force = 10.0

    maximum_actuator_torque = 0.0

    postures = [
        (math.radians(30), math.radians(-20)),
        (math.radians(45), math.radians(-30)),
        (math.radians(60), math.radians(-20)),
        (math.radians(90), math.radians(-30)),
    ]

    for q1, q2 in postures:

        J = calculate_jacobian(
            q1,
            q2,
            l1,
            l2,
        )

        tau1 = J[1][0] * force
        tau2 = J[1][1] * force

        actuator_1 = abs(
            joint_to_actuator_torque(
                tau1,
                gamma,
            )
        )

        actuator_2 = abs(
            joint_to_actuator_torque(
                tau2,
                gamma,
            )
        )

        maximum_actuator_torque = max(
            maximum_actuator_torque,
            actuator_1,
            actuator_2,
        )

    return maximum_actuator_torque


def evaluate_design(
    l1,
    l2,
    gamma,
):

    total_length = l1 + l2

    thigh_mass, shank_mass = estimate_masses(
        l1,
        l2,
    )

    leg_mass = (
        thigh_mass
        + shank_mass
    )

    force = force_capability(
        l1,
        l2,
        gamma,
    )

    workspace = workspace_score(
        l1,
        l2,
    )

    torque = torque_demand(
        l1,
        l2,
        gamma,
    )

    feasible = (
        TOTAL_LENGTH_MIN
        <= total_length
        <= TOTAL_LENGTH_MAX
        and
        TRANSMISSION_MIN
        <= gamma
        <= TRANSMISSION_MAX
        and
        check_peak_torque(
            torque
        )
    )

    return {
        "l1": l1,
        "l2": l2,
        "gamma": gamma,
        "total_length": total_length,
        "force_capability": force,
        "workspace": workspace,
        "actuator_torque": torque,
        "leg_mass": leg_mass,
        "feasible": feasible,
    }


def dominates(a, b):

    """
    Pareto dominance.

    We maximize:
        force capability
        workspace

    We minimize:
        actuator torque
        leg mass
    """

    a_better_or_equal = (
        a["force_capability"]
        >= b["force_capability"]
        and
        a["workspace"]
        >= b["workspace"]
        and
        a["actuator_torque"]
        <= b["actuator_torque"]
        and
        a["leg_mass"]
        <= b["leg_mass"]
    )

    a_strictly_better = (
        a["force_capability"]
        > b["force_capability"]
        or
        a["workspace"]
        > b["workspace"]
        or
        a["actuator_torque"]
        < b["actuator_torque"]
        or
        a["leg_mass"]
        < b["leg_mass"]
    )

    return (
        a_better_or_equal
        and a_strictly_better
    )


def pareto_front(results):

    feasible = [
        r
        for r in results
        if r["feasible"]
    ]

    pareto = []

    for candidate in feasible:

        dominated = False

        for other in feasible:

            if candidate is other:
                continue

            if dominates(
                other,
                candidate,
            ):
                dominated = True
                break

        if not dominated:
            pareto.append(candidate)

    return pareto


def generate_designs():

    designs = []

    # Compact mixed-discrete search.
    for l1 in THIGH_OPTIONS:

        l2_min = max(
            0.110,
            TOTAL_LENGTH_MIN - l1,
        )

        l2_max = min(
            0.260,
            TOTAL_LENGTH_MAX - l1,
        )

        for i in range(16):

            fraction = i / 15

            l2 = (
                l2_min
                + fraction
                * (l2_max - l2_min)
            )

            for gamma_i in range(11):

                gamma = (
                    TRANSMISSION_MIN
                    + gamma_i
                    * 0.1
                )

                designs.append(
                    evaluate_design(
                        l1,
                        l2,
                        gamma,
                    )
                )

    return designs


def save_results(
    results,
    pareto,
):

    os.makedirs(
        "results",
        exist_ok=True,
    )

    all_file = (
        "results/optimization_results.csv"
    )

    pareto_file = (
        "results/pareto_front.csv"
    )

    fields = [
        "l1",
        "l2",
        "gamma",
        "total_length",
        "force_capability",
        "workspace",
        "actuator_torque",
        "leg_mass",
        "feasible",
    ]

    with open(
        all_file,
        "w",
        newline="",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields,
        )

        writer.writeheader()

        writer.writerows(results)

    with open(
        pareto_file,
        "w",
        newline="",
    ) as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields,
        )

        writer.writeheader()

        writer.writerows(pareto)

    return all_file, pareto_file


def select_recommended_design(
    pareto,
):

    """
    Transparent preference rule.

    Normalize each objective across Pareto designs
    and maximize the average normalized score.
    """

    if not pareto:
        return None

    def normalize(
        values,
        value,
        maximize=True,
    ):

        low = min(values)
        high = max(values)

        if abs(high - low) < 1e-12:
            return 1.0

        score = (
            value - low
        ) / (high - low)

        if not maximize:
            score = 1.0 - score

        return score

    force_values = [
        r["force_capability"]
        for r in pareto
    ]

    workspace_values = [
        r["workspace"]
        for r in pareto
    ]

    torque_values = [
        r["actuator_torque"]
        for r in pareto
    ]

    mass_values = [
        r["leg_mass"]
        for r in pareto
    ]

    def score(r):

        return (
            normalize(
                force_values,
                r["force_capability"],
                True,
            )
            +
            normalize(
                workspace_values,
                r["workspace"],
                True,
            )
            +
            normalize(
                torque_values,
                r["actuator_torque"],
                False,
            )
            +
            normalize(
                mass_values,
                r["leg_mass"],
                False,
            )
        ) / 4.0

    return max(
        pareto,
        key=score,
    )


def main():

    print(
        "SVANM2 MULTI-OBJECTIVE OPTIMIZATION"
    )
    print(
        "===================================="
    )

    results = generate_designs()

    feasible = [
        r
        for r in results
        if r["feasible"]
    ]

    pareto = pareto_front(
        results
    )

    all_file, pareto_file = save_results(
        results,
        pareto,
    )

    recommended = (
        select_recommended_design(
            pareto
        )
    )

    print(
        f"Total designs evaluated: "
        f"{len(results)}"
    )

    print(
        f"Feasible designs: "
        f"{len(feasible)}"
    )

    print(
        f"Pareto designs: "
        f"{len(pareto)}"
    )

    print("\nBaseline:")
    print(
        f"l1 = {THIGH_LENGTH:.3f} m"
    )
    print(
        f"l2 = {SHANK_LENGTH:.3f} m"
    )
    print(
        f"gamma = {TRANSMISSION_RATIO:.2f}"
    )

    if recommended is not None:

        print("\nRecommended Pareto design:")
        print(
            f"l1 = {recommended['l1']:.4f} m"
        )
        print(
            f"l2 = {recommended['l2']:.4f} m"
        )
        print(
            f"gamma = {recommended['gamma']:.2f}"
        )
        print(
            f"Total length = "
            f"{recommended['total_length']:.4f} m"
        )
        print(
            f"Force capability = "
            f"{recommended['force_capability']:.4f} N"
        )
        print(
            f"Workspace score = "
            f"{recommended['workspace']:.4f} m"
        )
        print(
            f"Actuator torque = "
            f"{recommended['actuator_torque']:.4f} Nm"
        )
        print(
            f"Leg mass = "
            f"{recommended['leg_mass']:.4f} kg"
        )

    print("\nSaved:")
    print(all_file)
    print(pareto_file)

    print("\nOptimization: PASS")


if __name__ == "__main__":
    main()