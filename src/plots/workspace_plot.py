"""
Generate usable workspace and force-capability plots.
"""

import csv
import os

import matplotlib.pyplot as plt


INPUT_FILE = "results/workspace_force.csv"
OUTPUT_DIR = "figures"


def load_data():

    x = []
    y = []
    force = []
    usable = []

    with open(
        INPUT_FILE,
        "r",
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            x.append(
                float(row["x_m"])
            )

            y.append(
                float(row["y_m"])
            )

            force.append(
                float(row["worst_force_N"])
            )

            usable.append(
                row["usable"] == "True"
            )

    return x, y, force, usable


def create_workspace_plot():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    x, y, force, usable = load_data()

    plt.figure()

    plt.scatter(
        x,
        y,
        c=force,
        s=12,
    )

    plt.xlabel(
        "Foot X Position (m)"
    )

    plt.ylabel(
        "Foot Y Position (m)"
    )

    plt.title(
        "Quadruped Leg Worst-Direction Force Capability"
    )

    plt.colorbar(
        label="Worst-Direction Force (N)"
    )

    plt.axis("equal")

    plt.grid(True)

    plt.tight_layout()

    output = os.path.join(
        OUTPUT_DIR,
        "force_capability_workspace.png",
    )

    plt.savefig(
        output,
        dpi=300,
    )

    plt.close()

    return output


def create_usable_workspace_plot():

    os.makedirs(
        OUTPUT_DIR,
        exist_ok=True,
    )

    x, y, force, usable = load_data()

    usable_x = []
    usable_y = []

    for xi, yi, valid in zip(
        x,
        y,
        usable,
    ):

        if valid:
            usable_x.append(xi)
            usable_y.append(yi)

    plt.figure()

    plt.scatter(
        usable_x,
        usable_y,
        s=12,
    )

    plt.xlabel(
        "Foot X Position (m)"
    )

    plt.ylabel(
        "Foot Y Position (m)"
    )

    plt.title(
        "Usable Cartesian Workspace"
    )

    plt.axis("equal")

    plt.grid(True)

    plt.tight_layout()

    output = os.path.join(
        OUTPUT_DIR,
        "usable_workspace.png",
    )

    plt.savefig(
        output,
        dpi=300,
    )

    plt.close()

    return output


if __name__ == "__main__":

    force_plot = create_workspace_plot()

    workspace_plot = (
        create_usable_workspace_plot()
    )

    print(
        "Workspace plots generated:"
    )

    print(force_plot)
    print(workspace_plot)