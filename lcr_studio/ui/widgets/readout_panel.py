
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QHBoxLayout, QLabel, QVBoxLayout


class ReadoutPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame {
                background-color: #091310;
                border: 1px solid #1f3a30;
                border-radius: 6px;
            }
            QLabel {
                border: none;
                background: transparent;
            }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(4)

        top_row = QHBoxLayout()
        self.sec_label = QLabel("R = --- Ω")
        self.sec_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 13px; font-weight: 600;")
        self.freq_label = QLabel("10.0 kHz")
        self.freq_label.setStyleSheet("color: #34d399; font-family: 'Consolas', monospace; font-size: 13px; font-weight: 600;")
        top_row.addWidget(self.sec_label)
        top_row.addStretch()
        top_row.addWidget(self.freq_label)
        layout.addLayout(top_row)

        mid_row = QHBoxLayout()
        self.param_symbol = QLabel("C")
        self.param_symbol.setStyleSheet("color: #34d399; font-family: 'Consolas', monospace; font-size: 32px; font-weight: 700;")
        self.primary_value = QLabel("---.-- nF")
        self.primary_value.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.primary_value.setStyleSheet("color: #a7f3d0; font-family: 'Consolas', monospace; font-size: 34px; font-weight: 700;")
        mid_row.addWidget(self.param_symbol)
        mid_row.addStretch()
        mid_row.addWidget(self.primary_value)
        layout.addLayout(mid_row)

        bot_row = QHBoxLayout()
        self.tol_label = QLabel("TOL: --.- %")
        self.tol_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 11px;")
        self.circuit_label = QLabel("[ SER ]")
        self.circuit_label.setStyleSheet("color: #38bdf8; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 700;")
        self.level_label = QLabel("0.50 Vrms")
        self.level_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 11px;")
        bot_row.addWidget(self.tol_label)
        bot_row.addStretch()
        bot_row.addWidget(self.circuit_label)
        bot_row.addStretch()
        bot_row.addWidget(self.level_label)
        layout.addLayout(bot_row)

    def update_reading(self, symbol: str, primary: str, secondary: str, freq: str, level: str, mode: str, tol_text: str = "TOL: OK"):
        self.param_symbol.setText(symbol)
        self.primary_value.setText(primary)
        self.sec_label.setText(secondary)
        self.freq_label.setText(freq)
        self.level_label.setText(level)
        self.circuit_label.setText(f"[ {mode} ]")
        self.tol_label.setText(tol_text)
