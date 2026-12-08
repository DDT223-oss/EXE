import numpy as np
def phase_diff_deg(v_p: complex, i_p: complex) -> float:
    return float(np.degrees(np.angle(v_p / i_p)))
