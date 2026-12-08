import numpy as np
def find_series_resonance(freqs: np.ndarray, z_vals: np.ndarray) -> float:
    idx = int(np.argmin(np.abs(np.imag(z_vals))))
    return float(freqs[idx])
