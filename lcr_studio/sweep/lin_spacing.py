import numpy as np
def lin_freqs(start_hz: float, stop_hz: float, points: int) -> np.ndarray:
    return np.linspace(start_hz, stop_hz, max(points, 2))
