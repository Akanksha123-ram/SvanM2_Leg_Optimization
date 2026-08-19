import math
import numpy as np

from src.kinematics.forward_kinematics import forward_kinematics
from src.kinematics.jacobian import calculate_jacobian


def workspace_radius(l1, l2):
    """
    Maximum reachable radial distance.

    Unit: m
    """
    return l1 + l2


def minimum_workspace_radius(l1, l2):
    """
    Minimum theoretical radial distance.

    Unit: m
    """
    return abs(l1 - l2)


def jacobian_matrix(q1, q2, l1, l2):
    return np.asarray(
        calculate_jacobian(
            q1,
            q2,
            l1,
            l2,
        ),
        dtype=float,
    )


def force_capacity(
    q1,
    q2,
    l1,
    l2,
    actuator_torque,
    transmission_ratio,
):
    """
    Estimate isotropic foot-force capability.

    F = J^{-T} tau_joint

    Returns a conservative scalar based on
    the smallest singular value of J.
    """

    J = jacobian_matrix(
        q1,
        q2,
        l1,
        l2,
    )

    singular_values = np.linalg.svd(
        J,
        compute_uv=False,
    )

    sigma_min = singular_values[-1]

    if sigma_min < 1e-8:
        return 0.0

    joint_torque = (
        actuator_torque
        * transmission_ratio
    )

    return abs(joint_torque) * sigma_min


def sensitivity_metric(
    q1,
    q2,
    l1,
    l2,
):
    """
    Proprioceptive sensitivity proxy.

    Larger minimum singular value indicates
    better transmission of foot-force information
    through the kinematic Jacobian.
    """

    J = jacobian_matrix(
        q1,
        q2,
        l1,
        l2,
    )

    singular_values = np.linalg.svd(
        J,
        compute_uv=False,
    )

    return float(
        singular_values[-1]
    )


def effective_foot_mass(
    q1,
    q2,
    l1,
    l2,
    mass_matrix,
    direction,
):
    """
    Operational-space effective mass:

        m_eff = 1 / (d^T Lambda^-1 d)

    where:

        Lambda = J^-T M J^-1

    """

    J = jacobian_matrix(
        q1,
        q2,
        l1,
        l2,
    )

    direction = np.asarray(
        direction,
        dtype=float,
    )

    direction = (
        direction
        / np.linalg.norm(direction)
    )

    if abs(np.linalg.det(J)) < 1e-8:
        return float("inf")

    M = np.asarray(
        mass_matrix,
        dtype=float,
    )

    J_inv = np.linalg.inv(J)

    Lambda = (
        J_inv.T
        @ M
        @ J_inv
    )

    inv_lambda = np.linalg.inv(
        Lambda
    )

    denominator = (
        direction.T
        @ inv_lambda
        @ direction
    )

    if denominator <= 0:
        return float("inf")

    return float(
        1.0 / denominator
    )


def leg_mass(
    thigh_mass,
    shank_mass,
):
    """
    Total moving leg mass.

    Unit: kg
    """

    return (
        thigh_mass
        + shank_mass
    )


def morphology_constraint(
    l1,
    l2,
):
    """
    Check total leg-length constraint.

    Returns True if:

        0.35 <= L <= 0.45
    """

    total_length = l1 + l2

    return (
        0.35
        <= total_length
        <= 0.45
    )


def transmission_constraint(
    gamma,
):
    return (
        1.0
        <= gamma
        <= 2.0
    )