from PySide6.QtWidgets import QDoubleSpinBox
class BiasControl(QDoubleSpinBox):
    def __init__(self): super().__init__(); self.setRange(0.0, 5.0); self.setValue(0.0); self.setSuffix(' Vdc')
