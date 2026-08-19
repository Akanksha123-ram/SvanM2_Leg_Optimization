"""
Transmission model verification tests.
"""

import math

from config.baseline import (
    TRANSMISSION_RATIO,
    PEAK_ACTUATOR_TORQUE,
)

from src.transmission.transmission import (
    joint_to_actuator_torque,
    actuator_to_joint_torque,
    check_peak_torque,
    torque_margin,
)


def test_torque_round_trip():
    """
    Joint -> actuator -> joint must recover
    the original torque.
    """

    test_torques = [
        -10.0,
        -5.0,
        0.0,
        5.0,
        10.0,
    ]

    for joint_torque in test_torques:

        actuator_torque = joint_to_actuator_torque(
            joint_torque,
            TRANSMISSION_RATIO,
        )

        recovered = actuator_to_joint_torque(
            actuator_torque,
            TRANSMISSION_RATIO,
        )

        assert math.isclose(
            recovered,
            joint_torque,
            rel_tol=1e-10,
            abs_tol=1e-10,
        )


def test_peak_torque_limit():

    # Exactly at the limit must pass.
    assert check_peak_torque(
        PEAK_ACTUATOR_TORQUE
    )

    # Slightly above the limit must fail.
    assert not check_peak_torque(
        PEAK_ACTUATOR_TORQUE + 0.001
    )


def test_torque_margin():

    actuator_torque = 5.0

    margin = torque_margin(
        actuator_torque
    )

    expected = (
        PEAK_ACTUATOR_TORQUE
        - abs(actuator_torque)
    )

    assert math.isclose(
        margin,
        expected,
        rel_tol=1e-10,
        abs_tol=1e-10,
    )


def test_invalid_transmission_ratio():

    try:
        joint_to_actuator_torque(
            10.0,
            0.0,
        )
    except ValueError:
        pass
    else:
        raise AssertionError(
            "Zero transmission ratio should raise ValueError."
        )