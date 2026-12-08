import numpy as np
from lcr_studio.dsp.lock_in import lock_in_demod
def test_lockin():
    t = np.arange(1000)/10000.0
    p = lock_in_demod(np.cos(2*np.pi*1000*t), 10000.0, 1000.0)
    assert abs(abs(p) - 1.0) < 0.02
