"""
Plot angle versus gravity torque.
"""

import csv
import os

import matplotlib.pyplot as plt


INPUT_FILE = "results/angle_sweep_v2.csv"
OUTPUT_DIR = "figures"
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR,
    "angle_vs_torque.png",
)


def load_data():

    angles = []
    torques = []

    with open(
        INPUT_FILE,
        "r",
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            angles.append(
                float(row["Angle_deg"])
            )

            torques.append(
                float(row["Gravity_Torque_Nm"])
            )

    return angles, torques


def create_plot():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    angles, torques = load_data()

    plt.figure()

    plt.plot(
        angles,
        torques,
        marker="o",
    )

    plt.xlabel(
        "Thigh Angle (degrees)"
    )

    plt.ylabel(
        "Gravity Torque (Nm)"
    )

    plt.title(
        "SvanM2 Leg Angle vs Gravity Torque"
    )

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        OUTPUT_FILE,
        dpi=300,
    )

    plt.close()

    return OUTPUT_FILE


if __name__ == "__main__":

    output = create_plot()

    print(
        "Plot generated successfully:"
    )

    print(output)