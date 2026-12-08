from PySide6.QtWidgets import QLabel
class CalStatusBadge(QLabel):
    def __init__(self): super().__init__('CAL: OPEN/SHORT READY')
