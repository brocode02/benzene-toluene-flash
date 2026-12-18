import numpy as np
import pytest

from rachford_rice import (
    calculate_phase_compositions,
    rachford_rice,
    solve_vapor_fraction,
)


def test_two_phases():
    Z = np.array([0.4, 0.6])
    k = np.array([1.8, 0.6])

    assert solve_vapor_fraction(Z, k) == pytest.approx(0.25)


def test_liquid_only():
    Z = np.array([0.4, 0.6])
    k = np.array([0.5, 0.2])
    assert solve_vapor_fraction(Z, k) == pytest.approx(0)


def test_vapour_only():
    Z = np.array([0.4, 0.6])
    k = np.array([2.0, 1.5])

    assert solve_vapor_fraction(Z, k) == pytest.approx(1)


def test_material_balance():
    Z = np.array([0.4, 0.6])
    k = np.array([1.8, 0.6])
    beta = solve_vapor_fraction(Z, k)
    x, y = calculate_phase_compositions(beta, Z, k)
    assert pytest.approx(Z) == (1 - beta) * x + beta * y


def test_mole_fraction_validity():

    Z = np.array([0.4, 0.6])
    k = np.array([1.8, 0.6])
    beta = solve_vapor_fraction(Z, k)
    x, y = calculate_phase_compositions(beta, Z, k)
    assert np.isclose(np.sum(x), 1)
    assert np.isclose(np.sum(y), 1)


def test_residual():

    Z = np.array([0.4, 0.6])
    k = np.array([1.8, 0.6])
    beta = solve_vapor_fraction(Z, k)
    assert 1e-10 > abs(rachford_rice(beta, Z, k))
