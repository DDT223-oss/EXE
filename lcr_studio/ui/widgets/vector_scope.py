
import math
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QPainter, QPen
from PySide6.QtWidgets import QWidget


class VectorScope(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.phase_deg = -45.0
        self.magnitude_norm = 0.75
        self.setMinimumSize(130, 130)

    def set_vector(self, phase_deg: float, mag_norm: float = 0.8):
        self.phase_deg = max(-90.0, min(90.0, phase_deg))
        self.magnitude_norm = max(0.15, min(0.95, mag_norm))
        self.update()

    def paintEvent(self, event):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        w, h = self.width(), self.height()
        cx, cy = w // 2, h // 2
        r = min(cx, cy) - 10

        p.fillRect(self.rect(), QColor("#090c10"))
        p.setPen(QPen(QColor("#1e293b"), 1))
        p.drawEllipse(cx - r, cy - r, r * 2, r * 2)
        p.drawEllipse(cx - r // 2, cy - r // 2, r, r)
        p.drawLine(cx - r, cy, cx + r, cy)
        p.drawLine(cx, cy - r, cx, cy + r)

        p.setPen(QPen(QColor("#38bdf8"), 2))
        p.drawLine(cx, cy, cx + int(r * 0.85), cy)

        rad = math.radians(self.phase_deg)
        vx = cx + int(r * self.magnitude_norm * math.cos(rad))
        vy = cy - int(r * self.magnitude_norm * math.sin(rad))
        p.setPen(QPen(QColor("#f59e0b"), 2.5))
        p.drawLine(cx, cy, vx, vy)
        p.setBrush(QColor("#f59e0b"))
        p.drawEllipse(vx - 3, vy - 3, 6, 6)

        p.setPen(QColor("#94a3b8"))
        p.drawText(6, 14, f"θ = {self.phase_deg:+.1f}°")
