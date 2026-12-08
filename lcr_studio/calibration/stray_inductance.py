import numpy as np

class StrayInductanceCompensator:
    def __init__(self, loop_inductance_h: float = 0.0) -> None:
        self.loop_inductance_h = loop_inductance_h

    def remove_inductance(self, z_measured: complex, freq_hz: float) -> complex:
        return z_measured - complex(0.0, 2.0 * np.pi * freq_hz * self.loop_inductance_h)
