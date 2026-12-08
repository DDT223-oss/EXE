import numpy as np
def compute_z(v_phasor: complex, i_phasor: complex) -> complex:
    return v_phasor / i_phasor if abs(i_phasor) > 1e-15 else complex(1e12, 0.0)
