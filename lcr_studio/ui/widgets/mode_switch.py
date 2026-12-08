from PySide6.QtWidgets import QComboBox
class ModeSwitch(QComboBox):
    def __init__(self): super().__init__(); self.addItems(['AUTO', 'C + ESR', 'L + Q', 'R + X', '|Z| + θ'])
