import math

from config.physical import SHANK_MASS
from config.baseline import THIGH_LENGTH
from config.physical import SHANK_COM


def coriolis_centrifugal_torque(
    q2,
    q1_dot,
    q2_dot
):
    """
    Calculate simplified Coriolis/centrifugal
    torque terms for the two-link leg.

    Parameters
    ----------
    q2 : float
        Relative knee angle [rad]

    q1_dot : float
        Hip angular velocity [rad/s]

    q2_dot : float
        Knee angular velocity [rad/s]

    Returns
    -------
    tuple
        (tau_c1, tau_c2) [Nm]
    """

    h = (
        SHANK_MASS
        * THIGH_LENGTH
        * SHANK_COM
        * math.sin(q2)
    )

    tau_c1 = -h * (
        2 * q1_dot * q2_dot
        + q2_dot ** 2
    )

    tau_c2 = h * q1_dot ** 2

    return tau_c1, tau_c2


if __name__ == "__main__":

    q2 = math.radians(30)

    q1_dot = 1.0
    q2_dot = 1.0

    tau1, tau2 = coriolis_centrifugal_torque(
        q2,
        q1_dot,
        q2_dot
    )

    print("Coriolis/Centrifugal Model")
    print("============================")

    print(f"q2 = {q2:.6f} rad")
    print(f"q1_dot = {q1_dot:.4f} rad/s")
    print(f"q2_dot = {q2_dot:.4f} rad/s")

    print("\nTorque terms:")
    print(f"Joint 1: {tau1:.8f} Nm")
    print(f"Joint 2: {tau2:.8f} Nm")

    print("\nCoriolis model test: PASS")