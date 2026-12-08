from dataclasses import dataclass, field
from typing import Dict

@dataclass
class ThermalCompTable:
    range_tempco_ppm: Dict[int, float] = field(default_factory=lambda: {0: 15.0, 1: 15.0, 2: 25.0, 3: 50.0, 4: 100.0})

    def correct_range(self, z_val: complex, range_idx: int, temp_c: float) -> complex:
        ppm = self.range_tempco_ppm.get(range_idx, 25.0)
        return z_val * (1.0 - (ppm * 1e-6 * (temp_c - 25.0)))
