from dataclasses import dataclass

@dataclass(frozen=True)
class ReferenceStandard:
    label: str
    nominal_r_ohm: float

STANDARD_100_OHM = ReferenceStandard("100R Precision Foil", 100.0)
