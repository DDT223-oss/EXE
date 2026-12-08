from typing import Dict

class GainTrimTable:
    def __init__(self) -> None:
        self._gains: Dict[int, float] = {i: 1.0 for i in range(8)}

    def apply(self, z_val: complex, range_idx: int) -> complex:
        return z_val * self._gains.get(range_idx, 1.0)
