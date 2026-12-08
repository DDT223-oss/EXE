import numpy as np
from .fixture_model import CalPoint, FixtureModel

class ShortCalibration:
    def __init__(self, max_short_resistance_ohm: float = 5.0) -> None:
        self.max_short_resistance_ohm = max_short_resistance_ohm

    def record(self, model: FixtureModel, freq_hz: float, z_measured: complex) -> CalPoint:
        if z_measured.real > self.max_short_resistance_ohm:
            raise ValueError(f"Short resistance {z_measured.real:.3f} ohm exceeds limit.")
        point = model.points.get(freq_hz, CalPoint(frequency_hz=freq_hz))
        point.z_short = z_measured
        model.upsert_point(point)
        model.short_valid = True
        return point

    def estimate_stray_inductance(self, freq_hz: float, z_short: complex) -> float:
        omega = 2.0 * np.pi * freq_hz
        return float(z_short.imag / omega) if omega > 0 else 0.0

    def compensate(self, z_raw: complex, z_short: complex) -> complex:
        return z_raw - z_short
