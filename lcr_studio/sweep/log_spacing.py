import numpy as np
def log_freqs(start_hz: float, stop_hz: float, points: int) -> np.ndarray:
    return np.geomspace(max(start_hz, 1.0), max(stop_hz, 1.0), max(points, 2))
