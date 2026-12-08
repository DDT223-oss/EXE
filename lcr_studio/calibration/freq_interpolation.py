import numpy as np
from .fixture_model import CalPoint, FixtureModel

class FrequencyInterpolator:
    def interpolate(self, model: FixtureModel, target_freq_hz: float) -> CalPoint:
        freqs = model.get_frequencies()
        if len(freqs) == 0:
            return CalPoint(frequency_hz=target_freq_hz)
        if target_freq_hz in model.points:
            return model.points[target_freq_hz]
        if len(freqs) == 1:
            base = model.points[freqs[0]]
            return CalPoint(target_freq_hz, base.y_open, base.z_short, base.z_load_meas, base.z_load_ref)
        log_f = np.log10(np.maximum(freqs, 1e-3))
        log_t = np.log10(max(target_freq_hz, 1e-3))
        return CalPoint(
            frequency_hz=target_freq_hz,
            y_open=self._interp_c(log_t, log_f, [model.points[f].y_open for f in freqs]),
            z_short=self._interp_c(log_t, log_f, [model.points[f].z_short for f in freqs]),
            z_load_meas=self._interp_c(log_t, log_f, [model.points[f].z_load_meas for f in freqs]),
            z_load_ref=self._interp_c(log_t, log_f, [model.points[f].z_load_ref for f in freqs]),
        )

    @staticmethod
    def _interp_c(x: float, xp: np.ndarray, vals: list[complex]) -> complex:
        return complex(float(np.interp(x, xp, [v.real for v in vals])), float(np.interp(x, xp, [v.imag for v in vals])))
