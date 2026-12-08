import numpy as np
def mag_phase_deg(z: complex) -> tuple[float, float]:
    return float(abs(z)), float(np.degrees(np.angle(z)))
