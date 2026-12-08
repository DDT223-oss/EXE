from dataclasses import dataclass, field
from typing import Dict
import numpy as np

@dataclass
class CalPoint:
    frequency_hz: float
    y_open: complex = complex(0.0, 0.0)
    z_short: complex = complex(0.0, 0.0)
    z_load_meas: complex = complex(0.0, 0.0)
    z_load_ref: complex = complex(100.0, 0.0)

@dataclass
class FixtureModel:
    name: str = "Default 4mm Banana Leads"
    points: Dict[float, CalPoint] = field(default_factory=dict)
    open_valid: bool = False
    short_valid: bool = False
    load_valid: bool = False
    ambient_temp_c: float = 25.0

    def get_frequencies(self) -> np.ndarray:
        return np.array(sorted(self.points.keys()), dtype=float)

    def upsert_point(self, point: CalPoint) -> None:
        self.points[float(point.frequency_hz)] = point
