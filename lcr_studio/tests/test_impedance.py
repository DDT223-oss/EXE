from lcr_studio.dsp.impedance import compute_z
def test_z(): assert compute_z(10+0j, 2+0j) == 5+0j
