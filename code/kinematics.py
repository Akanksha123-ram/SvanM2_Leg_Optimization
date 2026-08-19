import math
from parameters import THIGH_LENGTH, SHANK_LENGTH

def forward_kinematics(q1, q2, l1, l2):
    """
    Calculate the foot position of a two-link planar leg.

    q1: first joint angle in radians
    q2: second joint angle in radians
    l1: thigh length in meters
    l2: shank length in meters

    Returns:
        x, y: foot position in meters
    """

    x = l1 * math.cos(q1) + l2 * math.cos(q1 + q2)
    y = l1 * math.sin(q1) + l2 * math.sin(q1 + q2)

    return x, y

if __name__ == "__main__":
    l1 = THIGH_LENGTH
    l2 = SHANK_LENGTH

    q1 = math.radians(90)
    q2 = math.radians(0)

    x, y = forward_kinematics(q1, q2, l1, l2)

    print("Foot position:")
    print("x =", x, "m")
    print("y =", y, "m")