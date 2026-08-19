"""
Map external foot force to joint torque.

tau = J^T * F
"""

from src.kinematics.jacobian import calculate_jacobian


def force_to_joint_torque(
    q1,
    q2,
    fx,
    fy,
):
    """
    Convert external foot force into joint torques.

    Parameters
    ----------
    q1, q2 : float
        Joint angles in radians.

    fx, fy : float
        External foot force in Newtons.

    Returns
    -------
    tuple
        Joint 1 and Joint 2 torque in Nm.
    """

    J = calculate_jacobian(q1, q2)

    j11, j12 = J[0]
    j21, j22 = J[1]

    tau1 = j11 * fx + j21 * fy
    tau2 = j12 * fx + j22 * fy

    return tau1, tau2


if __name__ == "__main__":

    import math

    q1 = math.radians(30)
    q2 = math.radians(20)

    fx = 0.0
    fy = 10.0

    tau1, tau2 = force_to_joint_torque(
        q1,
        q2,
        fx,
        fy,
    )

    print("FORCE MAPPING TEST")
    print("============================")

    print("Fx =", fx, "N")
    print("Fy =", fy, "N")

    print("\nJoint torque:")

    print(
        "Joint 1:",
        tau1,
        "Nm"
    )

    print(
        "Joint 2:",
        tau2,
        "Nm"
    )