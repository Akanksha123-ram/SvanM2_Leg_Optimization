"""
Physical model for the baseline SvanM2 leg.

This module defines the physical properties used by
the dynamics and optimization calculations.
"""

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)


def get_physical_model():
    """
    Return the baseline physical model.

    The current assessment model uses explicit test/estimated
    link properties. These values are kept centralized so that
    the dynamics model does not contain scattered magic numbers.
    """

    thigh_mass = 2.0
    shank_mass = 1.5

    thigh_com = THIGH_LENGTH / 2
    shank_com = SHANK_LENGTH / 2

    # Slender-rod inertia about one end:
    # I = (1/3) * m * L^2
    thigh_inertia = (
        (1.0 / 3.0)
        * thigh_mass
        * THIGH_LENGTH ** 2
    )

    shank_inertia = (
        (1.0 / 3.0)
        * shank_mass
        * SHANK_LENGTH ** 2
    )

    return {
        "thigh_mass": thigh_mass,
        "shank_mass": shank_mass,
        "thigh_com": thigh_com,
        "shank_com": shank_com,
        "thigh_inertia": thigh_inertia,
        "shank_inertia": shank_inertia,
    }


if __name__ == "__main__":

    model = get_physical_model()

    print("Physical Model")
    print("----------------------------")

    for key, value in model.items():
        print(f"{key}: {value}")