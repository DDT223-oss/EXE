import json
from pathlib import Path
def export_json(path: Path, data: dict): path.write_text(json.dumps(data, indent=2))
