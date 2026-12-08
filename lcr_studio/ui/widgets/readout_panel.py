from PySide6.QtWidgets import QGroupBox, QVBoxLayout, QLabel
from PySide6.QtCore import Qt

class ReadoutPanel(QGroupBox):
    def __init__(self):
        super().__init__("Primary Impedance Readout")
        lay = QVBoxLayout(self)
        self.lbl_main = QLabel("10.00 µF")
        self.lbl_main.setStyleSheet("font-size: 34px; font-weight: bold; color: #00e5ff;")
        self.lbl_main.setAlignment(Qt.AlignCenter)
        self.lbl_sub = QLabel("|Z|: 15.92 Ω   θ: -89.8°   ESR: 0.04 Ω")
        self.lbl_sub.setStyleSheet("font-size: 14px; color: #9fb3c8;")
        self.lbl_sub.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.lbl_main)
        lay.addWidget(self.lbl_sub)

    def update_reading(self, primary_str: str, sub_str: str):
        self.lbl_main.setText(primary_str)
        self.lbl_sub.setText(sub_str)
