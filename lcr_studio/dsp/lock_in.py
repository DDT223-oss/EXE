import numpy as np
def lock_in_demod(samples: np.ndarray, fs: float, f0: float) -> complex:
    t = np.arange(len(samples)) / fs
    ref = np.exp(-1j * 2.0 * np.pi * f0 * t)
    return complex(2.0 * np.mean(samples * ref))
