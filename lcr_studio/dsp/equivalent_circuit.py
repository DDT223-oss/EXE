import numpy as np
def solve_series_rlc(z: complex, freq_hz: float) -> dict:
    w = 2.0 * np.pi * max(freq_hz, 1e-3)
    r = float(z.real); x = float(z.imag)
    l_h = x / w if x > 0 else 0.0
    c_f = -1.0 / (w * x) if x < 0 else 0.0
    return {'R': r, 'X': x, 'L': l_h, 'C': c_f}
