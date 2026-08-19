"""
Baseline robot parameters for the SvanM2 leg model.

All dimensions are in meters.
Masses are in kilograms.
Torques are in Newton-metres.
Angles are in radians unless otherwise stated.
"""

# -----------------------------
# Robot baseline parameters
# -----------------------------

ROBOT_MASS = 13.0              # kg

TORSO_LENGTH = 0.400           # m
THIGH_LENGTH = 0.190           # m
SHANK_LENGTH = 0.175           # m

# Hip-mounted knee actuator transmission
TRANSMISSION_RATIO = 2.0

# Peak actuator torque
PEAK_ACTUATOR_TORQUE = 11.92    # Nm

# Gravity
GRAVITY = 9.81                  # m/s^2


# -----------------------------
# Baseline geometry
# -----------------------------

LEG_LENGTH = THIGH_LENGTH + SHANK_LENGTH


# -----------------------------
# Baseline design information
# -----------------------------

BASELINE = {
    "robot_mass": ROBOT_MASS,
    "torso_length": TORSO_LENGTH,
    "thigh_length": THIGH_LENGTH,
    "shank_length": SHANK_LENGTH,
    "transmission_ratio": TRANSMISSION_RATIO,
    "peak_actuator_torque": PEAK_ACTUATOR_TORQUE,
    "gravity": GRAVITY,
    "leg_length": LEG_LENGTH,
}