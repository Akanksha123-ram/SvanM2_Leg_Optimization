"""
Actuator transmission model for the SvanM2 leg.
"""

from config.baseline import (
    TRANSMISSION_RATIO,
    PEAK_ACTUATOR_TORQUE,
)


def joint_to_actuator_torque(
    joint_torque,
    transmission_ratio=TRANSMISSION_RATIO,
):
    """
    Convert joint torque to actuator torque.

    Convention used in the current model:

        actuator_torque = joint_torque / transmission_ratio
    """

    if transmission_ratio <= 0:
        raise ValueError(
            "Transmission ratio must be greater than zero."
        )

    return joint_torque / transmission_ratio


def actuator_to_joint_torque(
    actuator_torque,
    transmission_ratio=TRANSMISSION_RATIO,
):
    """
    Convert actuator torque back to joint torque.
    """

    if transmission_ratio <= 0:
        raise ValueError(
            "Transmission ratio must be greater than zero."
        )

    return actuator_torque * transmission_ratio


def check_peak_torque(
    actuator_torque,
    torque_limit=PEAK_ACTUATOR_TORQUE,
):
    """
    Check whether actuator torque is within
    the specified peak torque limit.
    """

    return abs(actuator_torque) <= torque_limit


def torque_margin(
    actuator_torque,
    torque_limit=PEAK_ACTUATOR_TORQUE,
):
    """
    Calculate remaining actuator torque margin.
    """

    return torque_limit - abs(actuator_torque)


if __name__ == "__main__":

    test_joint_torque = 10.0

    actuator_torque = joint_to_actuator_torque(
        test_joint_torque
    )

    recovered_joint_torque = actuator_to_joint_torque(
        actuator_torque
    )

    print("TRANSMISSION MODEL TEST")
    print("============================")

    print(
        "Transmission ratio:",
        TRANSMISSION_RATIO
    )

    print(
        "Input joint torque:",
        test_joint_torque,
        "Nm"
    )

    print(
        "Actuator torque:",
        actuator_torque,
        "Nm"
    )

    print(
        "Recovered joint torque:",
        recovered_joint_torque,
        "Nm"
    )

    print(
        "Peak actuator limit:",
        PEAK_ACTUATOR_TORQUE,
        "Nm"
    )

    print(
        "Torque margin:",
        torque_margin(actuator_torque),
        "Nm"
    )

    print(
        "Limit check:",
        "PASS"
        if check_peak_torque(actuator_torque)
        else "FAIL"
    )