import csv

from parameters import PEAK_ACTUATOR_TORQUE


input_file = "results/angle_sweep.csv"


angles = []
torques = []


with open(input_file, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        angle = float(row["Angle_deg"])
        torque = float(row["Gravity_Torque_Nm"])

        angles.append(angle)
        torques.append(torque)


print("Actuator Limit Analysis")
print("--------------------------------")

print(
    f"Actuator peak torque limit = "
    f"{PEAK_ACTUATOR_TORQUE:.2f} Nm"
)

print("\nAngle | Required Torque | Limit | Status")
print("----------------------------------------------")


for angle, torque in zip(angles, torques):

    if abs(torque) <= PEAK_ACTUATOR_TORQUE:
        status = "PASS"
    else:
        status = "FAIL"

    print(
        f"{angle:5.0f} | "
        f"{torque:15.4f} | "
        f"{PEAK_ACTUATOR_TORQUE:5.2f} | "
        f"{status}"
    )


# Find maximum absolute torque
max_index = max(
    range(len(torques)),
    key=lambda i: abs(torques[i])
)

max_torque = torques[max_index]
worst_angle = angles[max_index]


print("\nWorst-case result")
print("--------------------------------")

print(
    f"Maximum torque = "
    f"{max_torque:.4f} Nm"
)

print(
    f"Worst-case angle = "
    f"{worst_angle:.0f} degrees"
)

if abs(max_torque) <= PEAK_ACTUATOR_TORQUE:
    print("Overall actuator check: PASS")
else:
    print("Overall actuator check: FAIL")

# Torque margin
torque_margin = PEAK_ACTUATOR_TORQUE - abs(max_torque)

print("\nTorque Margin")
print("--------------------------------")

print(
    f"Actuator limit = "
    f"{PEAK_ACTUATOR_TORQUE:.4f} Nm"
)

print(
    f"Maximum required torque = "
    f"{abs(max_torque):.4f} Nm"
)

print(
    f"Remaining torque margin = "
    f"{torque_margin:.4f} Nm"
)