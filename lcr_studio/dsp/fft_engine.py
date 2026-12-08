import numpy as np
def compute_fft_phasor(samples: np.ndarray, sample_rate: float, target_freq: float) -> complex:
    n = len(samples)
    win = np.hanning(n)
    spec = np.fft.rfft(samples * win) * (2.0 / np.sum(win))
    freqs = np.fft.rfftfreq(n, 1.0 / sample_rate)
    idx = int(np.argmin(np.abs(freqs - target_freq)))
    return complex(spec[idx])
