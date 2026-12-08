from dataclasses import dataclass

@dataclass
class AppConfig:
    baud_rate: int = 115200
    sample_rate_hz: float = 20.0
    default_freq_hz: float = 1000.0
    default_level_v: float = 0.5
    theme: str = "dark"
    auto_range: bool = True
