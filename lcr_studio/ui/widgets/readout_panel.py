
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QFrame, QGridLayout, QHBoxLayout, QLabel, QVBoxLayout, QWidget


class CircuitSchematic(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.mode = "SER"
        self.comp = "C"
        self.setFixedSize(110, 32)

    def set_state(self, mode: str, comp: str):
        self.mode = mode
        self.comp = comp
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        pen = QPen(QColor("#34d399"), 1.8)
        p.setPen(pen)
        w, h = self.width(), self.height()
        mid = h // 2

        if self.mode == "SER":
            p.drawLine(4, mid, 22, mid)
            pts = [(22, mid), (26, mid-5), (32, mid+5), (38, mid-5), (44, mid+5), (48, mid)]
            for i in range(len(pts)-1):
                p.drawLine(*pts[i], *pts[i+1])
            p.drawLine(48, mid, 64, mid)
            if self.comp == "L":
                for x in (64, 72, 80):
                    p.drawArc(x, mid-5, 8, 10, 0, 180 * 16)
                p.drawLine(88, mid, w-4, mid)
            else:
                p.drawLine(64, mid-7, 64, mid+7)
                p.drawLine(72, mid-7, 72, mid+7)
                p.drawLine(72, mid, w-4, mid)
        else:
            p.drawLine(4, mid, 24, mid)
            p.drawLine(24, 6, 24, h-6)
            p.drawLine(w-24, 6, w-24, h-6)
            p.drawLine(w-24, mid, w-4, mid)
            p.drawLine(24, 6, 42, 6)
            p.drawRect(42, 3, 26, 6)
            p.drawLine(68, 6, w-24, 6)
            p.drawLine(24, h-6, 51, h-6)
            p.drawLine(51, h-11, 51, h-1)
            p.drawLine(57, h-11, 57, h-1)
            p.drawLine(57, h-6, w-24, h-6)


class ReadoutPanel(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet("""
            QFrame#lcdFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #06130e, stop:1 #0b1f17);
                border: 1px solid #10b981;
                border-radius: 8px;
            }
            QLabel { border: none; background: transparent; }
        """)
        self.setObjectName("lcdFrame")
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 10, 14, 10)
        layout.setSpacing(6)

        top_row = QHBoxLayout()
        self.sec_label = QLabel("R = ---.-- Ω")
        self.sec_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 13px; font-weight: 700;")
        self.badge_lbl = QLabel("● READY")
        self.badge_lbl.setStyleSheet("color: #38bdf8; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 700;")
        self.freq_label = QLabel("10.0 kHz")
        self.freq_label.setStyleSheet("color: #34d399; font-family: 'Consolas', monospace; font-size: 13px; font-weight: 700;")
        top_row.addWidget(self.sec_label)
        top_row.addStretch()
        top_row.addWidget(self.badge_lbl)
        top_row.addStretch()
        top_row.addWidget(self.freq_label)
        layout.addLayout(top_row)

        mid_row = QHBoxLayout()
        self.param_symbol = QLabel("C")
        self.param_symbol.setStyleSheet("color: #10b981; font-family: 'Consolas', monospace; font-size: 36px; font-weight: 800;")
        self.primary_value = QLabel("---.-- nF")
        self.primary_value.setAlignment(Qt.AlignRight | Qt.AlignVCenter)
        self.primary_value.setStyleSheet("color: #ecfdf5; font-family: 'Consolas', monospace; font-size: 38px; font-weight: 800;")
        mid_row.addWidget(self.param_symbol)
        mid_row.addStretch()
        mid_row.addWidget(self.primary_value)
        layout.addLayout(mid_row)

        bot_row = QHBoxLayout()
        self.tol_label = QLabel("TOL: --.- %")
        self.tol_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 600;")
        self.schematic = CircuitSchematic()
        self.level_label = QLabel("0.50 Vrms")
        self.level_label.setStyleSheet("color: #6ee7b7; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 600;")
        bot_row.addWidget(self.tol_label)
        bot_row.addStretch()
        bot_row.addWidget(self.schematic)
        bot_row.addStretch()
        bot_row.addWidget(self.level_label)
        layout.addLayout(bot_row)

        grid = QGridLayout()
        grid.setSpacing(6)
        self.metric_labels = {}
        for idx, (key, title) in enumerate([("Q", "Q FACTOR"), ("D", "DISSIPATION"), ("THETA", "PHASE θ"), ("Z", "|Z| IMPEDANCE")]):
            card = QFrame()
            card.setStyleSheet("background-color: #071913; border: 1px solid #164e3b; border-radius: 4px;")
            cl = QVBoxLayout(card)
            cl.setContentsMargins(6, 3, 6, 3)
            cl.setSpacing(1)
            t = QLabel(title)
            t.setStyleSheet("color: #34d399; font-size: 9px; font-weight: 700;")
            v = QLabel("---")
            v.setStyleSheet("color: #d1fae5; font-family: 'Consolas', monospace; font-size: 12px; font-weight: 700;")
            cl.addWidget(t)
            cl.addWidget(v)
            grid.addWidget(card, 0, idx)
            self.metric_labels[key] = v
        layout.addLayout(grid)

    def update_reading(self, symbol: str, primary: str, secondary: str, freq: str, level: str, mode: str,
                       tol_text: str = "TOL: N/A", passed: bool | None = None, q_val: str = "---",
                       d_val: str = "---", theta_val: str = "---", z_val: str = "---"):
        self.param_symbol.setText(symbol)
        self.primary_value.setText(primary)
        self.sec_label.setText(secondary)
        self.freq_label.setText(freq)
        self.level_label.setText(level)
        self.tol_label.setText(tol_text)
        self.schematic.set_state(mode, symbol)

        if passed is True:
            self.badge_lbl.setText("● PASS")
            self.badge_lbl.setStyleSheet("color: #4ade80; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 800;")
        elif passed is False:
            self.badge_lbl.setText("▲ FAIL")
            self.badge_lbl.setStyleSheet("color: #f87171; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 800;")
        else:
            self.badge_lbl.setText("● LIVE")
            self.badge_lbl.setStyleSheet("color: #38bdf8; font-family: 'Consolas', monospace; font-size: 11px; font-weight: 700;")

        self.metric_labels["Q"].setText(q_val)
        self.metric_labels["D"].setText(d_val)
        self.metric_labels["THETA"].setText(theta_val)
        self.metric_labels["Z"].setText(z_val)
