import numpy as np

from src.dynamics.mass_matrix import mass_matrix
from src.dynamics.gravity import gravity_vector
from src.dynamics.coriolis import coriolis_centrifugal_torque

from src.transmission.transmission import (
    joint_to_actuator_torque,
    check_peak_torque,
    torque_margin,
)


def dynamic_torque(
    q,
    q_dot,
    q_ddot
):
    """
    Calculate total joint torque:

        tau = M(q) q_ddot + C(q,q_dot) + g(q)

    Parameters
    ----------
    q : array-like
        Joint angles [rad]

    q_dot : array-like
        Joint velocities [rad/s]

    q_ddot : array-like
        Joint accelerations [rad/s^2]

    Returns
    -------
    numpy.ndarray
        Required joint torque [Nm]
    """

    q1, q2 = q
    q1_dot, q2_dot = q_dot
    q1_ddot, q2_ddot = q_ddot

    M = np.asarray(
        mass_matrix(q2),
        dtype=float
    )

    q_ddot_vec = np.array([
        q1_ddot,
        q2_ddot
    ])

    # Inertial contribution
    inertial = M @ q_ddot_vec

    # Coriolis/centrifugal contribution
    c1, c2 = coriolis_centrifugal_torque(
        q2,
        q1_dot,
        q2_dot
    )

    coriolis = np.array([
        c1,
        c2
    ])

    # Gravity contribution
    g1, g2 = gravity_vector(
        q1,
        q2
    )

    gravity = np.array([
        g1,
        g2
    ])

    total = inertial + coriolis + gravity

    return total


if __name__ == "__main__":

    q = np.array([
        np.radians(90),
        np.radians(0)
    ])

    q_dot = np.array([
        1.0,
        1.0
    ])

    q_ddot = np.array([
        2.0,
        2.0
    ])

    # Full dynamic joint torque
    torque = dynamic_torque(
        q,
        q_dot,
        q_ddot
    )

    # Convert joint torque to actuator torque
    actuator_torque = [
        joint_to_actuator_torque(torque[0]),
        joint_to_actuator_torque(torque[1]),
    ]

    # Check actuator limits
    feasible = [
        check_peak_torque(actuator_torque[0]),
        check_peak_torque(actuator_torque[1]),
    ]

    # Calculate remaining torque margin
    margins = [
        torque_margin(actuator_torque[0]),
        torque_margin(actuator_torque[1]),
    ]

    print("FULL DYNAMIC MODEL")
    print("============================")

    print("Joint angles [rad]:", q)
    print("Joint velocities [rad/s]:", q_dot)
    print("Joint accelerations [rad/s^2]:", q_ddot)

    print("\nRequired joint torque:")

    print(
        f"Joint 1: {torque[0]:.8f} Nm"
    )

    print(
        f"Joint 2: {torque[1]:.8f} Nm"
    )

    print("\nActuator-side torque:")

    print(
        f"Joint 1 actuator torque: "
        f"{actuator_torque[0]:.8f} Nm"
    )

    print(
        f"Joint 2 actuator torque: "
        f"{actuator_torque[1]:.8f} Nm"
    )

    print("\nActuator torque margins:")

    print(
        f"Joint 1 margin: "
        f"{margins[0]:.8f} Nm"
    )

    print(
        f"Joint 2 margin: "
        f"{margins[1]:.8f} Nm"
    )

    print("\nActuator limit validation:")

    print(
        "Joint 1:",
        "PASS" if feasible[0] else "FAIL"
    )

    print(
        "Joint 2:",
        "PASS" if feasible[1] else "FAIL"
    )

    print(
        "\nTransmission + dynamic model:",
        "PASS"
        if all(feasible)
        else "FAIL"
    )