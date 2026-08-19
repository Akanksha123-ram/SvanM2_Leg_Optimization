"""
Forward kinematics for the SvanM2 two-link planar leg.
"""

import math

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)


def forward_kinematics(
    q1,
    q2,
    l1=THIGH_LENGTH,
    l2=SHANK_LENGTH,
):
    """
    Calculate foot position.

    Parameters
    ----------
    q1 : float
        Hip/thigh angle in radians.

    q2 : float
        Knee relative angle in radians.

    l1 : float
        Thigh length in meters.

    l2 : float
        Shank length in meters.

    Returns
    -------
    tuple
        (x, y) foot position in meters.
    """

    x = (
        l1 * math.cos(q1)
        + l2 * math.cos(q1 + q2)
    )

    y = (
        l1 * math.sin(q1)
        + l2 * math.sin(q1 + q2)
    )

    return x, y


if __name__ == "__main__":

    q1 = math.radians(0)
    q2 = math.radians(0)

    x, y = forward_kinematics(q1, q2)

    print("FORWARD KINEMATICS TEST")
    print("============================")
    print("q1 =", q1, "rad")
    print("q2 =", q2, "rad")
    print("Foot x =", x, "m")
    print("Foot y =", y, "m")