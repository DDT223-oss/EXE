class TemperatureDriftCompensator:
    def __init__(self, ref_temp_c: float = 25.0, tempco_ppm: float = 25.0) -> None:
        self.ref_temp_c = ref_temp_c
        self.tempco_ppm = tempco_ppm

    def apply(self, z_value: complex, current_temp_c: float) -> complex:
        drift = (self.tempco_ppm * 1e-6) * (current_temp_c - self.ref_temp_c)
        return z_value / (1.0 + drift)
