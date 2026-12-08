from PySide6.QtWidgets import QTableWidget
class HistoryTable(QTableWidget):
    def __init__(self): super().__init__(0, 4); self.setHorizontalHeaderLabels(['Freq (Hz)', 'R (Ω)', 'X (Ω)', '|Z| (Ω)'])
