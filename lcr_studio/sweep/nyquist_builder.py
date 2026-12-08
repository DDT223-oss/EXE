import numpy as np
def nyquist_xy(z_vals: np.ndarray): return np.real(z_vals), -np.imag(z_vals)
