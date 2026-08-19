from physical_model import get_physical_model


model = get_physical_model()

print("PHYSICAL MODEL VERIFICATION")
print("============================")

# 1. Check robot mass
if model["robot_mass"] > 0:
    print("1. Robot mass: PASS")
else:
    print("1. Robot mass: FAIL")


# 2. Check link masses
if model["thigh_mass"] > 0 and model["shank_mass"] > 0:
    print("2. Link masses: PASS")
else:
    print("2. Link masses: FAIL")


# 3. Check COM locations
if (
    0 < model["thigh_com"] <= 0.190
    and
    0 < model["shank_com"] <= 0.175
):
    print("3. COM locations: PASS")
else:
    print("3. COM locations: FAIL")


# 4. Check inertia values
if (
    model["thigh_inertia"] > 0
    and
    model["shank_inertia"] > 0
):
    print("4. Inertia values: PASS")
else:
    print("4. Inertia values: FAIL")


# 5. Display values
print("\nModel values")
print("----------------------------")

print(
    "Thigh mass:",
    model["thigh_mass"],
    "kg"
)

print(
    "Shank mass:",
    model["shank_mass"],
    "kg"
)

print(
    "Thigh COM:",
    model["thigh_com"],
    "m"
)

print(
    "Shank COM:",
    model["shank_com"],
    "m"
)

print(
    "Thigh inertia:",
    model["thigh_inertia"],
    "kg*m^2"
)

print(
    "Shank inertia:",
    model["shank_inertia"],
    "kg*m^2"
)