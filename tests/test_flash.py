import numpy as np
import pytest

from flash import flash_calculation


def test_two_phase_equilibrium():
    T = 350
    P = 0.5
    z = [0.4, 0.6]

    result = flash_calculation(T, P, z)

    assert result["phase"] == "Two-phase equilibrium"

    assert result["Vapour fraction"] == pytest.approx(0.5909307964415221, abs=1e-6)
    assert result["saturation pressures"]["benzene"] == pytest.approx(
        0.9145788657159466, abs=1e-6
    )


def test_liquid_only_flash():
    T = 350
    P = 0.7
    z = [0.4, 0.6]

    result = flash_calculation(T, P, z)

    assert result["phase"] == "Liquid only"
    assert result["Vapour fraction"] == 0.0

    assert result["liquid composition"] is not None
    assert result["vapour composition"] is None


def test_vapour_only_flash():
    T = 350
    P = 0.2
    z = [0.4, 0.6]

    result = flash_calculation(T, P, z)

    assert result["phase"] == "Vapour only"

    assert result["Vapour fraction"] == 1.0

    assert result["liquid composition"] is None
    assert result["vapour composition"] is not None


def test_material_balance():
    T = 350
    P = 0.5
    z = np.array([0.4, 0.6])

    result = flash_calculation(T, P, z)
    beta = result["Vapour fraction"]
    x = np.array(
        [
            result["liquid composition"]["benzene"],
            result["liquid composition"]["toluene"],
        ]
    )

    y = np.array(
        [
            result["vapour composition"]["benzene"],
            result["vapour composition"]["toluene"],
        ]
    )
    assert result["phase"] == "Two-phase equilibrium"

    assert (1 - beta) * x + beta * y == pytest.approx(z)


def test_equilibrium_relationship():

    T = 350
    P = 0.5
    z = np.array([0.4, 0.6])

    result = flash_calculation(T, P, z)
    x = np.array(
        [
            result["liquid composition"]["benzene"],
            result["liquid composition"]["toluene"],
        ]
    )

    K = np.array(
        [
            result["K-values"]["benzene"],
            result["K-values"]["toluene"],
        ]
    )

    y = np.array(
        [
            result["vapour composition"]["benzene"],
            result["vapour composition"]["toluene"],
        ]
    )

    assert y / x == pytest.approx(K)
@pytest.mark.parametrize(
    "z",
    [
        [0.5, 0.6],     # sums to 1.1
        [-0.1, 1.1],    # negative fraction
        [np.nan, 1.0],  # not finite
        [1.0],          # wrong number of components
        [[0.4, 0.6]],   # 2D
    ],
)
def test_invalid_feed(z):
    with pytest.raises(ValueError):
        flash_calculation(350, 0.5, z)
