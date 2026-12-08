import numpy as np
def bode_mag_phase(z_vals: np.ndarray): return np.abs(z_vals), np.degrees(np.angle(z_vals))
