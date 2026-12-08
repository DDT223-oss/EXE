from lcr_studio.hardware.simulator import LCRSimulator
from .log_spacing import log_freqs
class SweepEngine:
    def __init__(self): self.sim = LCRSimulator()
    def run_freq_sweep(self, f0=100.0, f1=100000.0, pts=60):
        freqs = log_freqs(f0, f1, pts)
        zs = [self.sim.measure(float(f)) for f in freqs]
        return freqs, zs
