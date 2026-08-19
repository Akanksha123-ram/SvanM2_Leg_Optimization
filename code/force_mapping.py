import math

from parameters import THIGH_LENGTH, SHANK_LENGTH
from jacobian import calculate_jacobian


def force_to_joint_torque(J, Fx, Fy):
    """
    Map foot force to joint torque using:
        tau = J^T * F

    Fx: horizontal foot force in Newtons
    Fy: vertical foot force in Newtons

    Returns:
        tau1, tau2 in Nm
    """

    j11, j12 = J[0]
    j21, j22 = J[1]

    tau1 = j11 * Fx + j21 * Fy
    tau2 = j12 * Fx + j22 * Fy

    return tau1, tau2


if __name__ == "__main__":

    l1 = THIGH_LENGTH
    l2 = SHANK_LENGTH

    # Same test configuration used in kinematics/jacobian
    q1 = math.radians(90)
    q2 = math.radians(0)

    J = calculate_jacobian(
        q1, q2, l1, l2
    )

    # Example external foot force
    Fx = 0.0
    Fy = 10.0

    tau1, tau2 = force_to_joint_torque(
        J, Fx, Fy
    )

    print("Jacobian:")
    for row in J:
        print(row)

    print("\nExternal foot force:")
    print("Fx =", Fx, "N")
    print("Fy =", Fy, "N")

    print("\nJoint torque:")
    print("tau1 =", tau1, "Nm")
    print("tau2 =", tau2, "Nm")