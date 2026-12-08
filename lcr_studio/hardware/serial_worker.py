from PySide6.QtCore import QThread, Signal
import time
from .simulator import LCRSimulator
class SerialWorker(QThread):
    sample_ready = Signal(float, float, float)
    def __init__(self, freq_hz=1000.0):
        super().__init__()
        self.freq_hz = freq_hz
        self.running = True
        self.sim = LCRSimulator()
    def run(self):
        while self.running:
            z = self.sim.measure(self.freq_hz)
            self.sample_ready.emit(self.freq_hz, z.real, z.imag)
            time.sleep(0.08)
    def stop(self): self.running = False
