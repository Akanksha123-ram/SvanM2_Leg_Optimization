import math

from kinematics import forward_kinematics
from jacobian import calculate_jacobian


def numerical_jacobian(q1, q2, l1, l2, epsilon=1e-6):
    """
    Calculate Jacobian numerically using finite differences.
    """

    # Original foot position
    x0, y0 = forward_kinematics(q1, q2, l1, l2)

    # Change q1 slightly
    x1, y1 = forward_kinematics(q1 + epsilon, q2, l1, l2)

    dx_dq1 = (x1 - x0) / epsilon
    dy_dq1 = (y1 - y0) / epsilon

    # Change q2 slightly
    x2, y2 = forward_kinematics(q1, q2 + epsilon, l1, l2)

    dx_dq2 = (x2 - x0) / epsilon
    dy_dq2 = (y2 - y0) / epsilon

    return [
        [dx_dq1, dx_dq2],
        [dy_dq1, dy_dq2]
    ]


if __name__ == "__main__":

    l1 = 0.190
    l2 = 0.175

    q1 = math.radians(30)
    q2 = math.radians(20)

    analytical = calculate_jacobian(q1, q2, l1, l2)

    numerical = numerical_jacobian(q1, q2, l1, l2)

    print("Analytical Jacobian:")
    for row in analytical:
        print(row)

    print("\nNumerical Jacobian:")
    for row in numerical:
        print(row)