import json
from pathlib import Path
class SettingsManager:
    def __init__(self, path='settings.json'): self.path = Path(path); self.data = {}
    def save(self): self.path.write_text(json.dumps(self.data, indent=2))
