def antoine_pressure(T, A, B, C, T_range):
    """Saturation pressure in bar, T in K, log10 form."""
    T_min, T_max = T_range
    if not (T_min <= T <= T_max):
        raise ValueError(f"T = {T} K outside valid range {T_min}-{T_max} K")
    return 10 ** (A - B / (T + C))


def calculate_k_value(Psat, P):
    if P <= 0:
        raise ValueError("System pressure must be positive")
    return Psat / P


# (A, B, C, (Tmin, Tmax))
components = {
    "benzene": (4.72583, 1660.652, -1.461, (333.4, 373.5)),
    "toluene": (4.07827, 1343.943, -53.773, (308.52, 384.66)),
}
