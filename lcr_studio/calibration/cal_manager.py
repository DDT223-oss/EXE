from .auto_zero import AutoZeroController
from .fixture_model import FixtureModel
from .freq_interpolation import FrequencyInterpolator
from .gain_trim import GainTrimTable
from .lead_compensation import LeadCompensator
from .load_cal import LoadCalibration
from .open_cal import OpenCalibration
from .phase_trim import PhaseTrimTable
from .probe_offset import ProbeOffset
from .short_cal import ShortCalibration
from .temp_drift import TemperatureDriftCompensator

class CalibrationManager:
    def __init__(self) -> None:
        self.model = FixtureModel()
        self.open_cal = OpenCalibration()
        self.short_cal = ShortCalibration()
        self.load_cal = LoadCalibration()
        self.interpolator = FrequencyInterpolator()
        self.lead_comp = LeadCompensator()
        self.probe_offset = ProbeOffset()
        self.temp_comp = TemperatureDriftCompensator()
        self.gain_trim = GainTrimTable()
        self.phase_trim = PhaseTrimTable()
        self.auto_zero = AutoZeroController()
        self.use_lead_comp: bool = True
        self.current_temp_c: float = 25.0

    def apply(self, z_raw: complex, freq_hz: float, range_idx: int = 1) -> complex:
        z = self.gain_trim.apply(z_raw, range_idx)
        z = self.phase_trim.apply(z, freq_hz)
        z = self.temp_comp.apply(z, self.current_temp_c)
        pt = self.interpolator.interpolate(self.model, freq_hz)
        if self.model.open_valid and self.model.short_valid and self.model.load_valid:
            z = self.load_cal.apply_osl(z, pt)
        else:
            if self.model.short_valid:
                z = self.short_cal.compensate(z, pt.z_short)
            if self.model.open_valid:
                z = self.open_cal.compensate(z, pt.y_open)
            elif self.use_lead_comp:
                z = self.lead_comp.deembed(z, freq_hz)
        z = self.probe_offset.apply_impedance_trim(z, freq_hz)
        if self.auto_zero.is_active:
            z = self.auto_zero.delta(z)
        return z
