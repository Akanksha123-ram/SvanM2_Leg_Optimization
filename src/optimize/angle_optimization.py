import math

from config.baseline import (
    THIGH_LENGTH,
    PEAK_ACTUATOR_TORQUE,
    GRAVITY,
)


TEST_THIGH_MASS = 2.0
THIGH_COM = THIGH_LENGTH / 2


def gravity_torque(mass, com, angle_rad):
    """
    Calculate gravitational torque for a link.

    Parameters
    ----------
    mass : float
        Link mass [kg]

    com : float
        Distance from joint to COM [m]

    angle_rad : float
        Link angle [rad]

    Returns
    -------
    float
        Gravitational torque [Nm]
    """

    return (
        mass
        * GRAVITY
        * com
        * math.cos(angle_rad)
    )


def calculate_angle_torque(angle_deg):
    """
    Calculate gravity torque at a given thigh angle.
    """

    angle_rad = math.radians(angle_deg)

    return gravity_torque(
        TEST_THIGH_MASS,
        THIGH_COM,
        angle_rad,
    )


def evaluate_angles(
    start_angle=0,
    end_angle=90,
    step=10,
):
    """
    Evaluate gravity torque across an angle range.
    """

    results = []

    for angle in range(
        start_angle,
        end_angle + 1,
        step,
    ):

        torque = calculate_angle_torque(angle)

        feasible = (
            abs(torque)
            <= PEAK_ACTUATOR_TORQUE
        )

        results.append(
            {
                "angle": angle,
                "torque": torque,
                "feasible": feasible,
            }
        )

    return results


def find_best_configuration(results):
    """
    Select the feasible configuration
    requiring minimum absolute torque.
    """

    feasible = [
        result
        for result in results
        if result["feasible"]
    ]

    if not feasible:
        return None

    return min(
        feasible,
        key=lambda result: abs(
            result["torque"]
        ),
    )


if __name__ == "__main__":

    results = evaluate_angles()

    best = find_best_configuration(results)

    print("ANGLE OPTIMIZATION")
    print("============================")

    print(
        "Actuator limit:",
        PEAK_ACTUATOR_TORQUE,
        "Nm",
    )

    print("\nAngle | Torque | Status")
    print("----------------------------")

    for result in results:

        status = (
            "PASS"
            if result["feasible"]
            else "FAIL"
        )

        print(
            f"{result['angle']:5d} | "
            f"{result['torque']:8.4f} | "
            f"{status}"
        )

    print("\nOptimization result")
    print("----------------------------")

    if best is None:

        print(
            "No feasible configuration found."
        )

    else:

        print(
            "Best angle:",
            best["angle"],
            "degrees",
        )

        print(
            "Required torque:",
            f"{best['torque']:.4f}",
            "Nm",
        )

        print("Feasibility: PASS")