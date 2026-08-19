import math

from parameters import (
    ROBOT_MASS,
    THIGH_LENGTH,
    SHANK_LENGTH,
)


def link_com_distance(length):
    """
    Assume a uniform slender link.
    COM is located at half of the link length.
    """
    return length / 2.0


def rod_inertia_about_com(mass, length):
    """
    Centroidal inertia of a uniform slender rod.

    I = (1/12) * m * L^2
    """
    return (1.0 / 12.0) * mass * (length ** 2)


def get_physical_model():
    """
    Return the baseline physical model parameters.

    NOTE:
    Link masses are currently provisional test values.
    They must be replaced by sourced/assignment values
    before final assessment submission.
    """

    thigh_mass = 2.0
    shank_mass = 1.5

    thigh_com = link_com_distance(THIGH_LENGTH)
    shank_com = link_com_distance(SHANK_LENGTH)

    thigh_inertia = rod_inertia_about_com(
        thigh_mass,
        THIGH_LENGTH
    )

    shank_inertia = rod_inertia_about_com(
        shank_mass,
        SHANK_LENGTH
    )

    return {
        "robot_mass": ROBOT_MASS,

        "thigh_mass": thigh_mass,
        "shank_mass": shank_mass,

        "thigh_com": thigh_com,
        "shank_com": shank_com,

        "thigh_inertia": thigh_inertia,
        "shank_inertia": shank_inertia,
    }


if __name__ == "__main__":

    model = get_physical_model()

    print("PHYSICAL MODEL")
    print("============================")

    print("Robot mass:",
          model["robot_mass"], "kg")

    print("\nThigh:")
    print("Mass:", model["thigh_mass"], "kg")
    print("COM:", model["thigh_com"], "m")
    print("Inertia:",
          model["thigh_inertia"], "kg*m^2")

    print("\nShank:")
    print("Mass:", model["shank_mass"], "kg")
    print("COM:", model["shank_com"], "m")
    print("Inertia:",
          model["shank_inertia"], "kg*m^2")