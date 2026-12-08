from typing import List
from .fixture_model import FixtureModel

class CalibrationValidator:
    def validate(self, model: FixtureModel) -> List[str]:
        return [] if model.points else ["No calibration frequency points recorded."]
