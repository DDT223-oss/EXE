import numpy as np

class LeadCompensator:
    def __init__(self, r_ohm: float = 0.045, l_h: float = 0.85e-6, c_f: float = 45e-12) -> None:
        self.lead_resistance_ohm = r_ohm
        self.lead_inductance_h = l_h
        self.lead_capacitance_f = c_f

    def deembed(self, z_measured: complex, freq_hz: float) -> complex:
        omega = 2.0 * np.pi * freq_hz
        z_s = complex(self.lead_resistance_ohm, omega * self.lead_inductance_h)
        y_p = complex(0.0, omega * self.lead_capacitance_f)
        y_in = 1.0 / z_measured if abs(z_measured) > 1e-12 else complex(1e12, 0.0)
        y_rem = y_in - y_p
        return (1.0 / y_rem) - z_s if abs(y_rem) >= 1e-15 else complex(1e15, 0.0)
