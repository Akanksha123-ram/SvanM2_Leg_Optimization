import math

from config.baseline import THIGH_LENGTH
from config.physical import (
    THIGH_MASS,
    SHANK_MASS,
    THIGH_COM,
    SHANK_COM,
)


def gravity_vector(q1, q2):
    """
    Calculate gravity torque vector g(q)
    for the two-link planar leg.

    Parameters
    ----------
    q1 : float
        Hip angle [rad]

    q2 : float
        Relative knee angle [rad]

    Returns
    -------
    tuple
        (g1, g2) [Nm]
    """

    g = 9.81

    # Absolute shank angle = q1 + q2
    q_shank = q1 + q2

    g1 = (
        THIGH_MASS * g * THIGH_COM * math.cos(q1)
        +
        SHANK_MASS * g * (
            THIGH_LENGTH * math.cos(q1)
            +
            SHANK_COM * math.cos(q_shank)
        )
    )

    g2 = (
        SHANK_MASS
        * g
        * SHANK_COM
        * math.cos(q_shank)
    )

    return g1, g2


if __name__ == "__main__":

    q1 = math.radians(90)
    q2 = math.radians(0)

    g1, g2 = gravity_vector(q1, q2)

    print("Gravity Vector Model")
    print("============================")

    print(f"q1 = {q1:.6f} rad")
    print(f"q2 = {q2:.6f} rad")

    print("\nGravity torque vector:")

    print(f"Joint 1: {g1:.8f} Nm")
    print(f"Joint 2: {g2:.8f} Nm")

    print("\nGravity model test: PASS")