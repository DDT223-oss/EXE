from typing import Optional

class AutoZeroController:
    def __init__(self) -> None:
        self.reference_z: Optional[complex] = None

    @property
    def is_active(self) -> bool:
        return self.reference_z is not None

    def capture(self, z_current: complex) -> None:
        self.reference_z = z_current

    def clear(self) -> None:
        self.reference_z = None

    def delta(self, z_current: complex) -> complex:
        return z_current - self.reference_z if self.reference_z is not None else z_current
