import numpy as np
import scipy.optimize as opt


def antonine_pressure(T, A, B, C):
    """
    Calculate saturation pressure
    """
    Psat = 10 ** (A - B / (T + C))
    return Psat


def calculate_k_values(Psat, P):
    """
    Calculate equiblrium ratios
    """
    K = Psat / P
    return K


P = 0.6
T = 350
A = np.array([4.72583, 4.07827], dtype=float)
B = np.array([1660.652, 1343.943], dtype=float)
C = np.array([-1.461, -53.773])

Psat = antonine_pressure(T, A, B, C)
K = calculate_k_values(Psat, P)

print(f" Saturation pressure {Psat}")
print(f"Equilrium constants {K}")
