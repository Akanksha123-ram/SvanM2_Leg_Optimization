"""
Jacobian calculation for the SvanM2 two-link planar leg.
"""

import math

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)


def calculate_jacobian(
    q1,
    q2,
    l1=THIGH_LENGTH,
    l2=SHANK_LENGTH,
):
    """
    Calculate the 2x2 Jacobian matrix.
    """

    j11 = (
        -l1 * math.sin(q1)
        -l2 * math.sin(q1 + q2)
    )

    j12 = (
        -l2 * math.sin(q1 + q2)
    )

    j21 = (
        l1 * math.cos(q1)
        +l2 * math.cos(q1 + q2)
    )

    j22 = (
        l2 * math.cos(q1 + q2)
    )

    return [
        [j11, j12],
        [j21, j22],
    ]


if __name__ == "__main__":

    q1 = math.radians(0)
    q2 = math.radians(0)

    J = calculate_jacobian(q1, q2)

    print("JACOBIAN TEST")
    print("============================")

    for row in J:
        print(row)