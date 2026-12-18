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

    Uses scipy.optimize.brentq .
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
