from dataclasses import dataclass

@dataclass
class MeasurementState:
    connected: bool = False
    port_name: str = "SIMULATOR"
    freq_hz: float = 1000.0
    level_v: float = 0.5
    bias_v: float = 0.0
    mode: str = "AUTO"
    z_complex: complex = complex(100.0, 0.0)
    primary_label: str = "R"
    primary_value: float = 100.0
    primary_unit: str = "Ω"
    secondary_label: str = "θ"
    secondary_value: float = 0.0
    secondary_unit: str = "°"
