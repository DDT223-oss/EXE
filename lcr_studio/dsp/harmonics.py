import numpy as np
def harmonic_bins(fs: float, f0: float, n_fft: int) -> list[int]:
    return [int(round(k * f0 * n_fft / fs)) for k in range(1, 6)]
