import numpy as np
def unwrap_deg(angles_deg: np.ndarray) -> np.ndarray:
    return np.degrees(np.unwrap(np.radians(angles_deg)))
