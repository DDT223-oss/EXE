import numpy as np
from lcr_studio.dsp.fft_engine import compute_fft_phasor
def test_fft():
    t = np.arange(1000)/10000.0
    p = compute_fft_phasor(np.cos(2*np.pi*1000*t), 10000.0, 1000.0)
    assert abs(abs(p) - 1.0) < 0.05
