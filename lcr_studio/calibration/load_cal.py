from .fixture_model import CalPoint, FixtureModel

class LoadCalibration:
    def record(self, model: FixtureModel, freq_hz: float, z_measured: complex, z_reference: complex) -> CalPoint:
        point = model.points.get(freq_hz, CalPoint(frequency_hz=freq_hz))
        point.z_load_meas = z_measured
        point.z_load_ref = z_reference
        model.upsert_point(point)
        model.load_valid = True
        return point

    def apply_osl(self, z_dut_raw: complex, point: CalPoint) -> complex:
        y_o, z_s, z_m, z_std = point.y_open, point.z_short, point.z_load_meas, point.z_load_ref
        num = (z_dut_raw - z_s) * (1.0 - y_o * z_m)
        den = (1.0 - y_o * z_dut_raw) * (z_m - z_s)
        return z_std * (num / den) if abs(den) >= 1e-18 else z_dut_raw
