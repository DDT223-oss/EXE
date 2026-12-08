from dataclasses import dataclass
import numpy as np

@dataclass
class ProbeOffset:
    r_offset_ohm: float = 0.0
    l_offset_h: float = 0.0
    c_offset_f: float = 0.0

    def apply_impedance_trim(self, z_value: complex, freq_hz: float) -> complex:
        omega = 2.0 * np.pi * freq_hz
        return complex(z_value.real - self.r_offset_ohm, z_value.imag - omega * self.l_offset_h)
