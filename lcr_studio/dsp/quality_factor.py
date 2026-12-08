def quality_factor(z: complex) -> float:
    return abs(z.imag / z.real) if abs(z.real) > 1e-15 else 999.0
