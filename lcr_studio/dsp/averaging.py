import numpy as np
def complex_mean(vals: list[complex]) -> complex:
    return complex(np.mean(vals)) if vals else complex(0.0, 0.0)
