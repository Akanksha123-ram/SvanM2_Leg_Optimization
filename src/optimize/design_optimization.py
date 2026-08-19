import csv
import math
import os

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
    PEAK_ACTUATOR_TORQUE,
    TRANSMISSION_RATIO,
)

from config.physical import (
    THIGH_MASS,
    SHANK_MASS,
)


THIGH_OPTIONS = [
    0.190,
    0.208,
    0.240,
]

TOTAL_LENGTH_MIN = 0.35
TOTAL_LENGTH_MAX = 0.45

GAMMA_MIN = 1.0
GAMMA_MAX = 2.0

FORCE_TEST = 10.0


def calculate_reach(l1, l2):
    """
    Maximum planar reach.
    """

    return l1 + l2


def estimate_mass(l1, l2):
    """
    Simple geometry-scaled moving-leg mass estimate.

    The baseline physical masses are scaled according
    to link-length ratios. This is explicitly a proxy,
    not a validated structural mass model.
    """

    thigh_mass = (
        THIGH_MASS
        * l1
        / THIGH_LENGTH
    )

    shank_mass = (
        SHANK_MASS
        * l2
        / SHANK_LENGTH
    )

    return thigh_mass + shank_mass


def estimate_gravity_torque(l1, l2):
    """
    Conservative gravity torque proxy at a horizontal
    configuration.

    This is used only for design screening.
    """

    g = 9.81

    thigh_com = l1 / 2
    shank_com = l2 / 2

    thigh_mass = (
        THIGH_MASS
        * l1
        / THIGH_LENGTH
    )

    shank_mass = (
        SHANK_MASS
        * l2
        / SHANK_LENGTH
    )

    torque = (
        thigh_mass * g * thigh_com
        +
        shank_mass * g * (
            l1 + shank_com
        )
    )

    return torque


def evaluate_design(
    l1,
    l2,
    gamma,
):
    """
    Evaluate one candidate design.
    """

    total_length = l1 + l2

    reach = calculate_reach(
        l1,
        l2,
    )

    mass = estimate_mass(
        l1,
        l2,
    )

    joint_torque = estimate_gravity_torque(
        l1,
        l2,
    )

    actuator_torque = (
        joint_torque / gamma
    )

    feasible_length = (
        TOTAL_LENGTH_MIN
        <= total_length
        <= TOTAL_LENGTH_MAX
    )

    feasible_gamma = (
        GAMMA_MIN
        <= gamma
        <= GAMMA_MAX
    )

    feasible_torque = (
        abs(actuator_torque)
        <= PEAK_ACTUATOR_TORQUE
    )

    feasible = (
        feasible_length
        and feasible_gamma
        and feasible_torque
    )

    return {
        "l1_m": l1,
        "l2_m": l2,
        "gamma": gamma,
        "total_length_m": total_length,
        "reach_m": reach,
        "mass_kg": mass,
        "joint_torque_Nm": joint_torque,
        "actuator_torque_Nm": actuator_torque,
        "feasible": feasible,
    }


def dominates(a, b):
    """
    Pareto dominance.

    We maximize reach and minimize mass and actuator torque.
    """

    better_or_equal = (
        a["reach_m"] >= b["reach_m"]
        and
        a["mass_kg"] <= b["mass_kg"]
        and
        a["actuator_torque_Nm"]
        <= b["actuator_torque_Nm"]
    )

    strictly_better = (
        a["reach_m"] > b["reach_m"]
        or
        a["mass_kg"] < b["mass_kg"]
        or
        a["actuator_torque_Nm"]
        < b["actuator_torque_Nm"]
    )

    return (
        better_or_equal
        and strictly_better
    )


def find_pareto(results):
    """
    Extract nondominated feasible designs.
    """

    feasible = [
        r
        for r in results
        if r["feasible"]
    ]

    pareto = []

    for candidate in feasible:

        dominated = False

        for other in feasible:

            if other is candidate:
                continue

            if dominates(other, candidate):
                dominated = True
                break

        if not dominated:
            pareto.append(candidate)

    return pareto


def optimize():

    results = []

    # Small reproducible discrete search.
    l2_values = [
        round(
            TOTAL_LENGTH - l1,
            3
        )
        for l1 in THIGH_OPTIONS
        for TOTAL_LENGTH in [
            0.350,
            0.375,
            0.400,
            0.425,
            0.450,
        ]
        if 0.110 <= TOTAL_LENGTH - l1 <= 0.260
    ]

    for l1 in THIGH_OPTIONS:

        for l2 in l2_values:

            if not (
                0.110 <= l2 <= 0.260
            ):
                continue

            for gamma in [
                1.0,
                1.25,
                1.5,
                1.75,
                2.0,
            ]:

                result = evaluate_design(
                    l1,
                    l2,
                    gamma,
                )

                results.append(result)

    pareto = find_pareto(results)

    return results, pareto


def save_results(
    results,
    pareto,
):

    os.makedirs(
        "results",
        exist_ok=True,
    )

    all_file = (
        "results/design_optimization.csv"
    )

    pareto_file = (
        "results/pareto_designs.csv"
    )

    fields = list(
        results[0].keys()
    )

    with open(
        all_file,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
        )

        writer.writeheader()
        writer.writerows(results)

    with open(
        pareto_file,
        "w",
        newline="",
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fields,
        )

        writer.writeheader()
        writer.writerows(pareto)

    return all_file, pareto_file


if __name__ == "__main__":

    results, pareto = optimize()

    all_file, pareto_file = save_results(
        results,
        pareto,
    )

    baseline = evaluate_design(
        THIGH_LENGTH,
        SHANK_LENGTH,
        TRANSMISSION_RATIO,
    )

    feasible_count = sum(
        r["feasible"]
        for r in results
    )

    print(
        "MULTI-OBJECTIVE DESIGN OPTIMIZATION"
    )
    print("============================")

    print(
        "Total candidates:",
        len(results),
    )

    print(
        "Feasible candidates:",
        feasible_count,
    )

    print(
        "Pareto designs:",
        len(pareto),
    )

    print("\nBASELINE")
    print("----------------------------")

    for key, value in baseline.items():
        print(
            f"{key}: {value}"
        )

    print("\nPARETO SET")
    print("----------------------------")

    for i, design in enumerate(
        pareto,
        start=1,
    ):

        print(
            f"{i}: "
            f"l1={design['l1_m']:.3f} m, "
            f"l2={design['l2_m']:.3f} m, "
            f"gamma={design['gamma']:.2f}, "
            f"reach={design['reach_m']:.3f} m, "
            f"mass={design['mass_kg']:.3f} kg, "
            f"actuator torque="
            f"{design['actuator_torque_Nm']:.3f} Nm"
        )

    print("\nResults saved:")
    print(all_file)
    print(pareto_file)