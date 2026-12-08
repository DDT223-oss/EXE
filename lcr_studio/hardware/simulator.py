import math, random
class LCRSimulator:
    def __init__(self):
        self.r_dut = 47.0
        self.c_dut = 10e-6
        self.l_dut = 0.0
    def measure(self, freq_hz: float) -> complex:
        w = 2.0 * math.pi * max(freq_hz, 1.0)
        xc = -1.0 / (w * self.c_dut) if self.c_dut > 0 else 0.0
        xl = w * self.l_dut
        noise_r = random.gauss(0, 0.02)
        noise_x = random.gauss(0, 0.02)
        return complex(self.r_dut + noise_r, xl + xc + noise_x)
