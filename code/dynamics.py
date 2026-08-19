import math
from parameters import (
    ROBOT_MASS,
    THIGH_LENGTH,
    SHANK_LENGTH,
    TRANSMISSION_RATIO,
    PEAK_ACTUATOR_TORQUE,
    GRAVITY
)
from physical_model import get_physical_model

PHYSICAL_MODEL = get_physical_model()

THIGH_MASS = PHYSICAL_MODEL["thigh_mass"]
SHANK_MASS = PHYSICAL_MODEL["shank_mass"]

THIGH_COM = PHYSICAL_MODEL["thigh_com"]
SHANK_COM = PHYSICAL_MODEL["shank_com"]

THIGH_INERTIA = PHYSICAL_MODEL["thigh_inertia"]
SHANK_INERTIA = PHYSICAL_MODEL["shank_inertia"]

def gravity_force(mass):
    """
    Calculate gravitational force.

    mass: kg

    Returns:
        gravitational force in Newtons
    """

    return mass * GRAVITY

def gravity_torque(mass, com_distance, angle):
    """
    Calculate gravity torque for a simple planar link.

    mass: link mass in kg
    com_distance: distance from joint to COM in meters
    angle: link angle in radians

    Returns:
        gravity torque in Nm
    """

    return mass * GRAVITY * com_distance * math.cos(angle)

def two_link_gravity_torque(
    thigh_mass,
    thigh_com,
    thigh_angle,
    shank_mass,
    shank_com,
    shank_angle
):
    """
    Calculate simple gravity torques for two links.

    Returns:
        thigh_torque, shank_torque in Nm
    """

    thigh_torque = gravity_torque(
        thigh_mass,
        thigh_com,
        thigh_angle
    )

    shank_torque = gravity_torque(
        shank_mass,
        shank_com,
        shank_angle
    )

    return thigh_torque, shank_torque

def link_com_position(length_to_com, angle):
    """
    Calculate COM position of a single link
    relative to its joint.
    """

    x = length_to_com * math.cos(angle)
    y = length_to_com * math.sin(angle)

    return x, y

def shank_com_position(
    thigh_length,
    shank_com_distance,
    q1,
    q2
):
    """
    Calculate shank COM position relative to the hip.
    """

    x = (
        thigh_length * math.cos(q1)
        + shank_com_distance * math.cos(q2)
    )

    y = (
        thigh_length * math.sin(q1)
        + shank_com_distance * math.sin(q2)
    )

    return x, y

def gravity_torque_from_com(mass, com_x):
    """
    Calculate gravity torque about the reference joint
    using the COM x-position.

    mass: mass in kg
    com_x: horizontal COM position in meters

    Returns:
        gravity torque in Nm
    """

    gravity_force = mass * GRAVITY

    return -com_x * gravity_force

def calculate_com_positions(q1, q2):
    """
    Calculate test COM positions for the two-link leg.
    """

    # Temporary test COM distances
    r1 = 0.095
    r2 = 0.0875

    thigh_x, thigh_y = link_com_position(
        r1,
        q1
    )

    shank_x, shank_y = shank_com_position(
        THIGH_LENGTH,
        r2,
        q1,
        q2
    )

    return (
        (thigh_x, thigh_y),
        (shank_x, shank_y)
    )

def rod_inertia_about_end(mass, length):
    """
    Temporary slender-rod inertia model.

    mass: kg
    length: m

    Returns:
        inertia in kg*m^2
    """

    return (1 / 3) * mass * (length ** 2)

def inertial_torque(inertia, angular_acceleration):
    """
    Basic rotational inertial torque.

    inertia: kg*m^2
    angular_acceleration: rad/s^2

    Returns:
        torque in Nm
    """

    return inertia * angular_acceleration

def total_dynamic_torque(
    inertial_torque_value,
    coriolis_torque_value,
    gravity_torque_value
):
    return (
        inertial_torque_value
        + coriolis_torque_value
        + gravity_torque_value
    )

def coriolis_centrifugal_torque(
    shank_mass,
    thigh_length,
    shank_com_distance,
    q2,
    q1_dot,
    q2_dot
):
    """
    Calculate simplified two-link
    Coriolis/centrifugal torque terms.
    """

    h = (
        shank_mass
        * thigh_length
        * shank_com_distance
        * math.sin(q2)
    )

    tau_c1 = -h * (
        2 * q1_dot * q2_dot
        + q2_dot ** 2
    )

    tau_c2 = h * q1_dot ** 2

    return tau_c1, tau_c2

def combined_joint_torque(
    inertial_torque,
    coriolis_torque,
    gravity_torque
):
    """
    Combine the three dynamic torque contributions.
    """

    return (
        inertial_torque
        + coriolis_torque
        + gravity_torque
    )

def actuator_torque_from_joint_torque(
    joint_torque,
    transmission_ratio
):
    """
    Convert joint torque to actuator torque
    using the selected transmission convention.
    """

    return joint_torque / transmission_ratio

def check_actuator_limit(actuator_torque, torque_limit):
    """
    Check whether actuator torque is within its peak limit.
    """

    return abs(actuator_torque) <= torque_limit

def validate_actuator_torque(actuator_torque, torque_limit):
    """
    Validate actuator torque against the peak torque limit.
    """

    margin = torque_limit - abs(actuator_torque)

    if margin >= 0:
        status = "PASS"
    else:
        status = "FAIL"

    return status, margin

def calculate_dynamic_torque(
    inertia_torque,
    coriolis_torque,
    gravity_torque
):
    """
    Calculate total required joint torque.
    """

    total_torque = (
        inertia_torque
        + coriolis_torque
        + gravity_torque
    )

    return total_torque

if __name__ == "__main__":

    robot_mass = ROBOT_MASS

    force = gravity_force(robot_mass)

    print("Robot mass:", robot_mass, "kg")
    print("Gravity force:", force, "N") 

    # Basic gravity-function verification test
    test_mass = 2.0
    test_com = 0.1
    test_angle = math.radians(0)

    torque = gravity_torque(
        test_mass,
        test_com,
        test_angle
    )

    print("Test gravity torque:", torque, "Nm")

    thigh_test_mass = THIGH_MASS
    thigh_test_com = THIGH_COM
    thigh_test_angle = math.radians(0)

    shank_test_mass = SHANK_MASS
    shank_test_com = SHANK_COM
    shank_test_angle = math.radians(0)

    thigh_torque, shank_torque = two_link_gravity_torque(
        thigh_test_mass,
        thigh_test_com,
        thigh_test_angle,
        shank_test_mass,
        shank_test_com,
        shank_test_angle
    )

    print("Thigh test gravity torque:", thigh_torque, "Nm")
    print("Shank test gravity torque:", shank_torque, "Nm")

    print("\nGravity torque at different angles:")

    test_mass = 2.0
    test_com = 0.1

    for angle_deg in [0, 30, 45, 60, 90]:
        angle_rad = math.radians(angle_deg)

        torque = gravity_torque(
            test_mass,
            test_com,
            angle_rad
        )

        print(
            f"Angle = {angle_deg:>3} deg"
            f" -> Torque = {torque:.4f} Nm"
        )

    q1 = math.radians(90)
    q2 = math.radians(0)

    r1_test = THIGH_COM
    r2_test = SHANK_COM

    thigh_x, thigh_y = link_com_position(
        r1_test,
        q1
    )

    shank_x, shank_y = shank_com_position(
        THIGH_LENGTH,
        r2_test,
        q1,
        q2
    )

    print("\nCOM positions:")
    print("Thigh COM:", thigh_x, thigh_y)
    print("Shank COM:", shank_x, shank_y)

    thigh_mass_test = THIGH_MASS
    shank_mass_test = SHANK_MASS

    thigh_gravity_torque = gravity_torque_from_com(
        thigh_mass_test,
        thigh_x
    )

    shank_gravity_torque = gravity_torque_from_com(
        shank_mass_test,
        shank_x
    )

    print("\nGravity torque from COM:")
    print(
        "Thigh gravity torque:",
        thigh_gravity_torque,
        "Nm"
    )

    print(
        "Shank gravity torque:",
        shank_gravity_torque,
        "Nm"
    ) 

    q1 = math.radians(90)
    q2 = math.radians(0)

    thigh_com, shank_com = calculate_com_positions(
        q1,
        q2
    )

    print("\nIntegrated COM test:")
    print("Thigh COM:", thigh_com)
    print("Shank COM:", shank_com)

    thigh_mass_test = THIGH_MASS
    shank_mass_test = SHANK_MASS

    thigh_inertia = THIGH_INERTIA

    shank_inertia = SHANK_INERTIA

    print("\nTest link inertia:")
    print(
        "Thigh inertia:",
        thigh_inertia,
        "kg*m^2"
    )

    print(
        "Shank inertia:",
        shank_inertia,
        "kg*m^2"
    )

    test_acceleration = 5.0

    thigh_dynamic_torque = inertial_torque(
        thigh_inertia,
        test_acceleration
    )

    shank_dynamic_torque = inertial_torque(
        shank_inertia,
        test_acceleration
    )

    print("\nTest inertial torque:")
    print(
        "Thigh:",
        thigh_dynamic_torque,
        "Nm"
    )

    print(
        "Shank:",
        shank_dynamic_torque,
        "Nm"
    )

# Independent total-dynamic-torque function verification
    test_inertial = 0.1203
    test_coriolis = 0.05
    test_gravity = 1.2876

    total_torque = total_dynamic_torque(
        test_inertial,
        test_coriolis,
        test_gravity
    )

    print("\nTest total dynamic torque:")
    print("Torque:", total_torque, "Nm")

    q1_dot = 1.0
    q2_dot = 1.0

    print("\nJoint velocities:")
    print("q1_dot:", q1_dot, "rad/s")
    print("q2_dot:", q2_dot, "rad/s")

    q1_ddot = 2.0
    q2_ddot = 2.0

    print("\nJoint accelerations:")
    print("q1_ddot:", q1_ddot, "rad/s^2")
    print("q2_ddot:", q2_ddot, "rad/s^2")

    coriolis_1, coriolis_2 = coriolis_centrifugal_torque(
        shank_mass=SHANK_MASS,
        thigh_length=THIGH_LENGTH,
        shank_com_distance=SHANK_COM,
        q2=math.radians(30),
        q1_dot=1.0,
        q2_dot=1.0
    )

    print("\nCoriolis/Centrifugal torque:")
    print("Joint 1:", coriolis_1, "Nm")
    print("Joint 2:", coriolis_2, "Nm")

    total_joint1 = combined_joint_torque(
        thigh_dynamic_torque,
        coriolis_1,
        thigh_gravity_torque
    )

    total_joint2 = combined_joint_torque(
        shank_dynamic_torque,
        coriolis_2,
        shank_gravity_torque
    )

    print("\nCombined joint torque:")
    print("Joint 1:", total_joint1, "Nm")
    print("Joint 2:", total_joint2, "Nm")

    transmission_ratio = TRANSMISSION_RATIO

    actuator_joint1 = actuator_torque_from_joint_torque(
        total_joint1,
        transmission_ratio
    )

    actuator_joint2 = actuator_torque_from_joint_torque(
        total_joint2,
        transmission_ratio
    )

    print("\nTest actuator torque:")
    print("Joint 1 actuator torque:", actuator_joint1, "Nm")
    print("Joint 2 actuator torque:", actuator_joint2, "Nm")

    actuator_limit = PEAK_ACTUATOR_TORQUE

    joint1_ok = check_actuator_limit(
        actuator_joint1,
        actuator_limit
    )

    joint2_ok = check_actuator_limit(
        actuator_joint2,
        actuator_limit
    )

    print("\nActuator limit check:")
    print("Joint 1 within limit:", joint1_ok)
    print("Joint 2 within limit:", joint2_ok)

    status1, margin1 = validate_actuator_torque(
        actuator_joint1,
        actuator_limit
    )

    status2, margin2 = validate_actuator_torque(
        actuator_joint2,
        actuator_limit
    )

    print("\nFinal actuator validation:")
    print(
        "Joint 1:",
        status1,
        "| Margin:",
        margin1,
        "Nm"
    )

    print(
        "Joint 2:",
        status2,
        "| Margin:",
        margin2,
        "Nm"
    )

    test_total = calculate_dynamic_torque(
        0.10,
        0.05,
        1.20
    )

    print("\nDynamic model test:")
    print("Total torque:", test_total, "Nm")
