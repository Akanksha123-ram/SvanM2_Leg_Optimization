"""
Numerical verification of the analytical Jacobian.

The analytical Jacobian is compared with a finite-difference
approximation of the forward-kinematics function.
"""

import math

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)

from src.kinematics.forward_kinematics import (
    forward_kinematics,
)

from src.kinematics.jacobian import (
    calculate_jacobian,
)


def numerical_jacobian(
    q1,
    q2,
    epsilon=1e-6,
):
    """
    Calculate Jacobian using finite differences.
    """

    x_plus, y_plus = forward_kinematics(
        q1 + epsilon,
        q2,
    )

    x_minus, y_minus = forward_kinematics(
        q1 - epsilon,
        q2,
    )

    dx_dq1 = (
        x_plus - x_minus
    ) / (2 * epsilon)

    dy_dq1 = (
        y_plus - y_minus
    ) / (2 * epsilon)

    x_plus, y_plus = forward_kinematics(
        q1,
        q2 + epsilon,
    )

    x_minus, y_minus = forward_kinematics(
        q1,
        q2 - epsilon,
    )

    dx_dq2 = (
        x_plus - x_minus
    ) / (2 * epsilon)

    dy_dq2 = (
        y_plus - y_minus
    ) / (2 * epsilon)

    return [
        [dx_dq1, dx_dq2],
        [dy_dq1, dy_dq2],
    ]


def maximum_error(
    analytical,
    numerical,
):
    """
    Find maximum absolute element-wise error.
    """

    errors = []

    for i in range(2):
        for j in range(2):
            errors.append(
                abs(
                    analytical[i][j]
                    - numerical[i][j]
                )
            )

    return max(errors)


def run_verification():

    q1 = math.radians(30)
    q2 = math.radians(20)

    analytical = calculate_jacobian(
        q1,
        q2,
        THIGH_LENGTH,
        SHANK_LENGTH,
    )

    numerical = numerical_jacobian(
        q1,
        q2,
    )

    error = maximum_error(
        analytical,
        numerical,
    )

    tolerance = 1e-5

    passed = error <= tolerance

    return (
        analytical,
        numerical,
        error,
        tolerance,
        passed,
    )


if __name__ == "__main__":

    (
        analytical,
        numerical,
        error,
        tolerance,
        passed,
    ) = run_verification()

    print("NUMERICAL JACOBIAN VERIFICATION")
    print("============================")

    print("\nAnalytical Jacobian:")

    for row in analytical:
        print(row)

    print("\nNumerical Jacobian:")

    for row in numerical:
        print(row)

    print("\nMaximum absolute error:")
    print(error)

    print("\nTolerance:")
    print(tolerance)

    print("\nVerification:")
    print(
        "PASS"
        if passed
        else "FAIL"
    )