from lcr_studio.hardware.simulator import LCRSimulator
def test_sim(): assert LCRSimulator().measure(1000.0).imag < 0
