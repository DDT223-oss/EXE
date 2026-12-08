import json
from pathlib import Path
from .fixture_model import FixtureModel

class CalibrationStorage:
    def save(self, model: FixtureModel, path: Path) -> None:
        path.write_text(json.dumps({"name": model.name}), encoding="utf-8")
