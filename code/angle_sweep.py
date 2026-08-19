import math
import csv
import os

from parameters import THIGH_LENGTH, GRAVITY


# Temporary test mass for sweep validation.
# Do NOT treat this as final robot mass property.
TEST_THIGH_MASS = 2.0

THIGH_COM = THIGH_LENGTH / 2


def calculate_gravity_torque(angle_rad):
    """
    Calculate gravity torque of the thigh
    using the current test COM model.
    """

    lever_arm = THIGH_COM * math.cos(angle_rad)

    torque = TEST_THIGH_MASS * GRAVITY * lever_arm

    return torque


# Create results folder if it does not exist
os.makedirs("results", exist_ok=True)

output_file = "results/angle_sweep.csv"


with open(output_file, "w", newline="") as file:

    writer = csv.writer(file)

    # CSV header
    writer.writerow([
        "Angle_deg",
        "Gravity_Torque_Nm"
    ])

    print("Angle Sweep - Gravity Torque")
    print("--------------------------------")

    for angle_deg in range(0, 91, 10):

        angle_rad = math.radians(angle_deg)

        torque = calculate_gravity_torque(angle_rad)

        writer.writerow([
            angle_deg,
            torque
        ])

        print(
            f"Angle = {angle_deg:3d} deg "
            f"-> Gravity Torque = {torque:.4f} Nm"
        )


print("\nResults saved to:")
print(output_file)