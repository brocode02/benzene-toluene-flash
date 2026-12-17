from math import isfinite

import numpy as np
import scipy.optimize as opt


def rachford_rice(beta, z, K):
    """
    Calculate the Rachford-Rice equation for a given set of parameters.

    Parameters:
        beta: Vapour fraction
        z: Feed mole fractions
        K: Equilibrium ratios


    Returns:
        Rachford-Rice residual
    """
    return np.sum(z * (K - 1) / (1 + beta * (K - 1)))


def solve_vapor_fraction(z, K):
    """
    Determine whether the feed produces:
    - Liquid only
    - Vapour only
    - Two-phase equilibrium

    Use scipy.optimize.brentq for two-phase cases.
    """

    f0 = rachford_rice(0.0, z, K)
    f1 = rachford_rice(1.0, z, K)

    if np.isclose(f0, 0.0, atol=1e-14, rtol=0) and np.isclose(
        f1, 0.0, atol=1e-14, rtol=0
    ):
        raise ValueError(
            "Vapour fraction is indeterminate when all relevant K-values are 1."
        )

    if f0 <= 0.0:
        return 0.0

    if f1 >= 0.0:
        return 1.0

    return opt.brentq(rachford_rice, 0.0, 1.0, args=(z, K))


def calculate_phase_compositions(beta, z, k):
    """
    Calculate liquid and vapour mole fractions.

    Returns:
    x: Liquid compositions
    y: Vapour compositions

    """
    if beta == 0:
        return z, None
    if beta == 1:
        return None, z
    x = z / (1 + beta * (k - 1))
    y = k * x

    assert np.isclose(np.sum(x), 1.0), "Liquid mole fractions do not sum to 1."

    assert np.isclose(np.sum(y), 1.0), "Vapour mole fractions do not sum to 1."
    return x, y


if __name__ == "__main__":
    z = np.asarray([0.4, 0.6], dtype=float)
    k = np.asarray([1.8, 0.6], dtype=float)

    if z.ndim != 1 or k.ndim != 1 or z.shape != k.shape:
        raise ValueError("z and K must be one dimensional arrays of equal length")

    if not np.all(np.isfinite(z)) or not np.all(np.isfinite(k)):
        raise ValueError("Must contain finite values")

    if np.any(z < 0) or not np.isclose(np.sum(z), 1):
        raise ValueError("feed mole fraction must be nonnegative and sum equal to 1")

    if np.any(k <= 0):
        raise ValueError("K must be nonegative")

    beta = solve_vapor_fraction(z, k)
    liquid_compositions, vapour_compositions = calculate_phase_compositions(beta, z, k)

    print(f"Vapour fraction (beta): {beta}")
    print(f"Liquid compositions (x): {liquid_compositions}")
    print(f"Vapour compositions (y): {vapour_compositions}")
