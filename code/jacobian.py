import math

from parameters import THIGH_LENGTH, SHANK_LENGTH


def calculate_jacobian(q1, q2, l1, l2):
    """
    Calculate the 2x2 Jacobian matrix
    for a planar two-link leg.

    q1: first joint angle in radians
    q2: second joint angle in radians
    l1: thigh length in meters
    l2: shank length in meters
    """

    j11 = -l1 * math.sin(q1) - l2 * math.sin(q1 + q2)
    j12 = -l2 * math.sin(q1 + q2)

    j21 = l1 * math.cos(q1) + l2 * math.cos(q1 + q2)
    j22 = l2 * math.cos(q1 + q2)

    return [
        [j11, j12],
        [j21, j22]
    ]


if __name__ == "__main__":

    l1 = THIGH_LENGTH
    l2 = SHANK_LENGTH

    q1 = math.radians(90)
    q2 = math.radians(0)

    J = calculate_jacobian(q1, q2, l1, l2)

    print("Jacobian:")

    for row in J:
        print(row)