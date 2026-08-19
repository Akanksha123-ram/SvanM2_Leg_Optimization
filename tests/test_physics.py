"""
Automated physics-consistency tests for the SvanM2 leg.
"""

import math
import numpy as np

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
    PEAK_ACTUATOR_TORQUE,
)

from src.kinematics.forward_kinematics import (
    forward_kinematics,
)

from src.kinematics.jacobian import (
    calculate_jacobian,
)

from src.dynamics.mass_matrix import (
    mass_matrix,
)

from src.dynamics.gravity import (
    gravity_vector,
)

from src.transmission.transmission import (
    joint_to_actuator_torque,
    actuator_to_joint_torque,
    check_peak_torque,
)


def test_forward_kinematics():

    x, y = forward_kinematics(
        0.0,
        0.0,
    )

    expected_x = (
        THIGH_LENGTH
        + SHANK_LENGTH
    )

    assert abs(x - expected_x) < 1e-10
    assert abs(y) < 1e-10


def test_jacobian_finite_difference():

    q1 = math.radians(37)
    q2 = math.radians(-23)

    epsilon = 1e-6

    analytical = np.asarray(
        calculate_jacobian(
            q1,
            q2,
        ),
        dtype=float,
    )

    x1, y1 = forward_kinematics(
        q1 + epsilon,
        q2,
    )

    x2, y2 = forward_kinematics(
        q1 - epsilon,
        q2,
    )

    x3, y3 = forward_kinematics(
        q1,
        q2 + epsilon,
    )

    x4, y4 = forward_kinematics(
        q1,
        q2 - epsilon,
    )

    numerical = np.array(
        [
            [
                (x1 - x2)
                / (2 * epsilon),
                (x3 - x4)
                / (2 * epsilon),
            ],
            [
                (y1 - y2)
                / (2 * epsilon),
                (y3 - y4)
                / (2 * epsilon),
            ],
        ]
    )

    error = np.max(
        np.abs(
            analytical
            - numerical
        )
    )

    assert error < 1e-5


def test_mass_matrix_symmetry():

    for q2 in np.linspace(
        -math.pi,
        math.pi,
        21,
    ):

        M = np.asarray(
            mass_matrix(q2),
            dtype=float,
        )

        assert np.allclose(
            M,
            M.T,
            atol=1e-10,
        )


def test_mass_matrix_positive_definite():

    for q2 in np.linspace(
        -math.pi,
        math.pi,
        21,
    ):

        M = np.asarray(
            mass_matrix(q2),
            dtype=float,
        )

        eigenvalues = np.linalg.eigvalsh(
            M
        )

        assert np.all(
            eigenvalues > 0
        )


def test_gravity_vertical_posture():

    q1 = math.radians(90)
    q2 = 0.0

    g1, g2 = gravity_vector(
        q1,
        q2,
    )

    assert abs(g1) < 1e-8
    assert abs(g2) < 1e-8


def test_transmission_round_trip():

    joint_torque = 10.0

    actuator = joint_to_actuator_torque(
        joint_torque,
        2.0,
    )

    recovered = actuator_to_joint_torque(
        actuator,
        2.0,
    )

    assert abs(
        recovered
        - joint_torque
    ) < 1e-10


def test_actuator_limit():

    assert check_peak_torque(
        PEAK_ACTUATOR_TORQUE
    )

    assert not check_peak_torque(
        PEAK_ACTUATOR_TORQUE + 1.0
    )