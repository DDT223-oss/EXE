def conductance_s(z: complex) -> float:
    y = 1.0 / z if abs(z) > 1e-15 else 0j
    return float(y.real)
