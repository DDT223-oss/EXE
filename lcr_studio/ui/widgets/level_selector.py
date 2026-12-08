from PySide6.QtWidgets import QDoubleSpinBox
class LevelSelector(QDoubleSpinBox):
    def __init__(self): super().__init__(); self.setRange(0.05, 2.0); self.setValue(0.5); self.setSuffix(' Vrms')
