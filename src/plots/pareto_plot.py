"""
Generate Pareto-front plots for the SvanM2 leg optimization.
"""

import csv
import os

import matplotlib.pyplot as plt


INPUT_FILE = "results/optimization_results.csv"
PARETO_FILE = "results/pareto_front.csv"

OUTPUT_DIR = "figures"

PLOT_1 = os.path.join(
    OUTPUT_DIR,
    "pareto_force_vs_mass.png",
)

PLOT_2 = os.path.join(
    OUTPUT_DIR,
    "pareto_force_vs_torque.png",
)


def load_csv(filename):

    data = []

    with open(filename, "r") as file:

        reader = csv.DictReader(file)

        for row in reader:

            data.append(
                {
                    key: (
                        float(value)
                        if key != "feasible"
                        else value == "True"
                    )
                    for key, value in row.items()
                }
            )

    return data


def create_plots():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    all_results = load_csv(
        INPUT_FILE
    )

    pareto_results = load_csv(
        PARETO_FILE
    )

    feasible = [
        r for r in all_results
        if r["feasible"]
    ]

    # -------------------------------------------------
    # Plot 1: Force capability vs leg mass
    # -------------------------------------------------

    plt.figure()

    plt.scatter(
        [
            r["leg_mass"]
            for r in feasible
        ],
        [
            r["force_capability"]
            for r in feasible
        ],
        alpha=0.25,
        label="Feasible designs",
    )

    plt.scatter(
        [
            r["leg_mass"]
            for r in pareto_results
        ],
        [
            r["force_capability"]
            for r in pareto_results
        ],
        marker="o",
        label="Pareto designs",
    )

    plt.xlabel(
        "Moving Leg Mass (kg)"
    )

    plt.ylabel(
        "Force Capability (N)"
    )

    plt.title(
        "Pareto Front: Force Capability vs Leg Mass"
    )

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        PLOT_1,
        dpi=300,
    )

    plt.close()

    # -------------------------------------------------
    # Plot 2: Force capability vs actuator torque
    # -------------------------------------------------

    plt.figure()

    plt.scatter(
        [
            r["actuator_torque"]
            for r in feasible
        ],
        [
            r["force_capability"]
            for r in feasible
        ],
        alpha=0.25,
        label="Feasible designs",
    )

    plt.scatter(
        [
            r["actuator_torque"]
            for r in pareto_results
        ],
        [
            r["force_capability"]
            for r in pareto_results
        ],
        marker="o",
        label="Pareto designs",
    )

    plt.xlabel(
        "Maximum Actuator Torque (Nm)"
    )

    plt.ylabel(
        "Force Capability (N)"
    )

    plt.title(
        "Pareto Front: Force Capability vs Actuator Torque"
    )

    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    plt.savefig(
        PLOT_2,
        dpi=300,
    )

    plt.close()

    return PLOT_1, PLOT_2


if __name__ == "__main__":

    plot_1, plot_2 = create_plots()

    print(
        "PARETO PLOTS GENERATED"
    )

    print(
        "============================"
    )

    print(
        "Plot 1:",
        plot_1
    )

    print(
        "Plot 2:",
        plot_2
    )

    print(
        "\nPareto plotting: PASS"
    )