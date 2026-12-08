from PySide6.QtWidgets import QLabel
class LedIndicator(QLabel):
    def __init__(self): super().__init__('● LIVE')
