from lcr_studio.sweep.sweep_engine import SweepEngine
def test_sweep():
    f, z = SweepEngine().run_freq_sweep(100, 10000, 10)
    assert len(f) == 10 and len(z) == 10
