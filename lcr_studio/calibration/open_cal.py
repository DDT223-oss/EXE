import numpy as np
from .fixture_model import CalPoint, FixtureModel

class OpenCalibration:
    def __init__(self, max_stray_capacitance_f: float = 500e-12) -> None:
        self.max_stray_capacitance_f = max_stray_capacitance_f

    def record(self, model: FixtureModel, freq_hz: float, z_measured: complex) -> CalPoint:
        if abs(z_measured) < 1e-9:
            raise ValueError("Measured open impedance is near zero; check leads.")
        y_open = 1.0 / z_measured
        point = model.points.get(freq_hz, CalPoint(frequency_hz=freq_hz))
        point.y_open = y_open
        model.upsert_point(point)
        model.open_valid = True
        return point

    def estimate_stray_capacitance(self, freq_hz: float, y_open: complex) -> float:
        omega = 2.0 * np.pi * freq_hz
        return float(y_open.imag / omega) if omega > 0 else 0.0

    def compensate(self, z_raw: complex, y_open: complex) -> complex:
        y_raw = 1.0 / z_raw if abs(z_raw) > 1e-12 else complex(1e12, 0.0)
        y_dut = y_raw - y_open
        return 1.0 / y_dut if abs(y_dut) >= 1e-15 else complex(1e15, 0.0)
