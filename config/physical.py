# Physical properties of the SvanM2 leg

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH
)


# Temporary physical model values
# These are the values currently used by the validated prototype.

THIGH_MASS = 2.0
SHANK_MASS = 1.5

THIGH_COM = THIGH_LENGTH / 2
SHANK_COM = SHANK_LENGTH / 2


# Centroidal inertia of a slender rod:
# I = (1/12) * m * L^2

THIGH_INERTIA = (
    (1 / 12)
    * THIGH_MASS
    * THIGH_LENGTH**2
)

SHANK_INERTIA = (
    (1 / 12)
    * SHANK_MASS
    * SHANK_LENGTH**2
)

def get_physical_model():
    """
    Return the physical model parameters.

    Returns
    -------
    dict
        Physical properties of the two-link leg.
    """

    return {
        "thigh_mass": THIGH_MASS,
        "shank_mass": SHANK_MASS,
        "thigh_com": THIGH_COM,
        "shank_com": SHANK_COM,
        "thigh_inertia": THIGH_INERTIA,
        "shank_inertia": SHANK_INERTIA,
    }


if __name__ == "__main__":

    model = get_physical_model()

    print("Physical Model")
    print("============================")

    for key, value in model.items():
        print(f"{key}: {value}")