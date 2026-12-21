import numpy as np

from properties import antoine_pressure, calculate_k_value, components
from rachford_rice import (
    calculate_phase_compositions,
    solve_vapor_fraction,
)


def flash_calculation(T, P, z):
    z = np.array(z, dtype=float)
    names = list(components.keys())

    if z.ndim != 1:
        raise ValueError("Feed composition must be 1D")
    if z.size != len(names):
        raise ValueError("Feed composition must match the number of components")
    if not np.all(np.isfinite(z)):
        raise ValueError("Feed composition must be finite")
    if np.any(z < 0) or not np.isclose(np.sum(z), 1.0):
        raise ValueError("Feed composition must sum to 1 and be non-negative")

    if not np.isfinite(P) or P <= 0:
        raise ValueError("System pressure must be positive and finite")
    Psat = []
    for name in names:
        A, B, C, T_range = components[name]
        Psat.append(antoine_pressure(T, A, B, C, T_range))
    Psat = np.array(Psat)
    K = calculate_k_value(Psat, P)
    beta = solve_vapor_fraction(z, K)
    x, y = calculate_phase_compositions(beta, z, K)

    if beta == 0:
        phase = "Liquid only"
    elif beta == 1:
        phase = "Vapour only"
    else:
        phase = "Two-phase equilibrium"

    return {
        "phase": phase,
        "Vapour fraction": float(beta),
        "saturation pressures": dict(zip(names, Psat.tolist())),
        "K-values": dict(zip(names, K.tolist())),
        "liquid composition": None if x is None else dict(zip(names, x.tolist())),
        "vapour composition": None if y is None else dict(zip(names, y.tolist())),
    }


if __name__ == "__main__":
    result = flash_calculation(T=350, P=0.5, z=[0.4, 0.6])

    for key, value in result.items():
        print(f"{key}: {value}")
