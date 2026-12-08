def dissipation_factor(z: complex) -> float:
    return abs(z.real / z.imag) if abs(z.imag) > 1e-15 else 999.0
