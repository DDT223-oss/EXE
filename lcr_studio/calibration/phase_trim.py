import numpy as np

class PhaseTrimTable:
    def __init__(self) -> None:
        self._offsets_deg: dict[float, float] = {}

    def apply(self, z_val: complex, freq_hz: float) -> complex:
        if not self._offsets_deg:
            return z_val
        freqs = np.array(sorted(self._offsets_deg.keys()))
        vals = np.array([self._offsets_deg[f] for f in freqs])
        rad = np.deg2rad(float(np.interp(freq_hz, freqs, vals)))
        return z_val * np.exp(1j * rad)
