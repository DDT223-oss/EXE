import numpy as np
def estimate_snr_db(sig: np.ndarray, noise: np.ndarray) -> float:
    p_s = np.mean(np.abs(sig)**2); p_n = max(np.mean(np.abs(noise)**2), 1e-18)
    return float(10.0 * np.log10(p_s / p_n))
