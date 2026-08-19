import csv

from parameters import PEAK_ACTUATOR_TORQUE


input_file = "results/angle_sweep.csv"


results = []


with open(input_file, "r") as file:

    reader = csv.DictReader(file)

    for row in reader:

        angle = float(row["Angle_deg"])
        torque = float(row["Gravity_Torque_Nm"])

        results.append((angle, torque))


print("FINAL VALIDATION")
print("============================")


# 1. Check that data exists
if len(results) == 0:
    print("FAIL: No angle-sweep data found.")
    raise SystemExit

print("1. Angle sweep data: PASS")


# 2. Check actuator limit
limit_pass = all(
    abs(torque) <= PEAK_ACTUATOR_TORQUE
    for angle, torque in results
)

if limit_pass:
    print("2. Actuator torque limit: PASS")
else:
    print("2. Actuator torque limit: FAIL")


# 3. Find maximum torque
max_angle, max_torque = max(
    results,
    key=lambda item: abs(item[1])
)

print(
    f"3. Maximum torque: "
    f"{max_torque:.4f} Nm"
)

print(
    f"4. Worst-case angle: "
    f"{max_angle:.0f} degrees"
)


# 4. Calculate torque margin
margin = PEAK_ACTUATOR_TORQUE - abs(max_torque)

print(
    f"5. Torque margin: "
    f"{margin:.4f} Nm"
)


# 5. Overall status
if limit_pass and margin >= 0:
    print("6. Overall prototype validation: PASS")
else:
    print("6. Overall prototype validation: FAIL")