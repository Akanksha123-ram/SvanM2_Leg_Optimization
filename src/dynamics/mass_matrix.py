import math
import numpy as np

from config.baseline import (
    THIGH_LENGTH,
    SHANK_LENGTH,
)

from config.physical import (
    THIGH_MASS,
    SHANK_MASS,
    THIGH_COM,
    SHANK_COM,
    THIGH_INERTIA,
    SHANK_INERTIA,
)


def mass_matrix(
    q2,
    l1=THIGH_LENGTH,
    l2=SHANK_LENGTH,
    m1=THIGH_MASS,
    m2=SHANK_MASS,
):
    """
    Mass matrix of a planar two-link leg.

    Parameters
    ----------
    q2 : float
        Relative knee angle [rad]

    l1, l2 : float
        Thigh and shank lengths [m]

    m1, m2 : float
        Link masses [kg]

    Returns
    -------
    numpy.ndarray
        2x2 mass matrix [kg*m^2]

    Notes
    -----
    Link COMs are assumed at half-length.
    Centroidal rod inertia is I = mL^2/12.
    """

    c2 = math.cos(q2)

    c1 = l1 / 2.0
    c2_link = l2 / 2.0

    I1 = (1.0 / 12.0) * m1 * l1**2
    I2 = (1.0 / 12.0) * m2 * l2**2

    m11 = (
        I1
        + m1 * c1**2
        + I2
        + m2 * (
            l1**2
            + c2_link**2
            + 2.0 * l1 * c2_link * c2
        )
    )

    m12 = (
        I2
        + m2 * (
            c2_link**2
            + l1 * c2_link * c2
        )
    )

    m22 = (
        I2
        + m2 * c2_link**2
    )

    return np.array(
        [
            [m11, m12],
            [m12, m22],
        ],
        dtype=float,
    )


def is_symmetric(matrix, tolerance=1e-10):
    matrix = np.asarray(matrix, dtype=float)

    return np.allclose(
        matrix,
        matrix.T,
        atol=tolerance,
        rtol=0.0,
    )


def eigenvalues(matrix):
    matrix = np.asarray(matrix, dtype=float)

    return np.linalg.eigvalsh(matrix)


def is_positive_definite(matrix):
    values = eigenvalues(matrix)

    return np.all(values > 0.0)


def determinant(matrix):
    matrix = np.asarray(matrix, dtype=float)

    return float(np.linalg.det(matrix))


if __name__ == "__main__":

    q2 = math.radians(30)

    M = mass_matrix(q2)

    print("MASS MATRIX TEST")
    print("============================")

    print("q2 =", q2, "rad")

    print("\nM(q):")
    print(M)

    print("\nSymmetry check:")
    print(
        "PASS"
        if is_symmetric(M)
        else "FAIL"
    )

    print("\nEigenvalues:")
    print(eigenvalues(M))

    print("\nPositive-definite check:")
    print(
        "PASS"
        if is_positive_definite(M)
        else "FAIL"
    )

    print("\nDeterminant:")
    print(determinant(M))