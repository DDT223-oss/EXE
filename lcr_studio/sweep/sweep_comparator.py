import numpy as np
def max_deviation_pct(z_a: np.ndarray, z_b: np.ndarray) -> float:
    return float(np.max(np.abs(z_a - z_b) / np.maximum(np.abs(z_b), 1e-12)) * 100.0)
