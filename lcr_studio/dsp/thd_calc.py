import numpy as np
def compute_thd_percent(mag_bins: np.ndarray, fund_idx: int) -> float:
    fund = max(float(mag_bins[fund_idx]), 1e-12)
    harm = np.sqrt(np.sum(mag_bins[fund_idx*2::fund_idx]**2))
    return float((harm / fund) * 100.0)
