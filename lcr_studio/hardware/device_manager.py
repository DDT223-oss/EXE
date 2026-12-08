from .simulator import LCRSimulator
class DeviceManager:
    def __init__(self): self.sim = LCRSimulator(); self.port = 'SIMULATOR'
    def read_impedance(self, freq_hz: float) -> complex: return self.sim.measure(freq_hz)
