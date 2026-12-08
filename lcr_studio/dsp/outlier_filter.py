import numpy as np
def median_filter_real(vals: list[float]) -> float:
    return float(np.median(vals)) if vals else 0.0
