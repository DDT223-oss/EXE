def within_tolerance(val: float, nom: float, pct: float) -> bool:
    return abs(val - nom) <= abs(nom) * (pct / 100.0)
