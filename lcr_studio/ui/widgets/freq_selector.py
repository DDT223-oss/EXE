from PySide6.QtWidgets import QComboBox
class FreqSelector(QComboBox):
    def __init__(self): super().__init__(); self.addItems(['100 Hz', '120 Hz', '1 kHz', '10 kHz', '50 kHz', '100 kHz']); self.setCurrentIndex(2)
