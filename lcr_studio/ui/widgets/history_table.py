
from datetime import datetime
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QAction, QColor
from PySide6.QtWidgets import QMenu, QTableWidget, QTableWidgetItem, QHeaderView


class HistoryTable(QTableWidget):
    set_alert_requested = Signal(dict)

    COLUMNS = ["Time", "Primary", "Secondary", "Frequency", "Test Signal", "Mode", "Tolerance", "Sec. Tolerance"]

    def __init__(self, parent=None):
        super().__init__(0, len(self.COLUMNS), parent)
        self.setHorizontalHeaderLabels(self.COLUMNS)
        self.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.verticalHeader().setVisible(False)
        self.setSelectionBehavior(QTableWidget.SelectRows)
        self.setEditTriggers(QTableWidget.NoEditTriggers)
        self.setContextMenuPolicy(Qt.CustomContextMenu)
        self.customContextMenuRequested.connect(self._open_context_menu)
        self._row_payloads = []

    def add_measurement(self, payload: dict, passed: bool | None):
        row = self.rowCount()
        self.insertRow(row)
        self._row_payloads.append(payload)

        ts = datetime.now().strftime("%H:%M:%S.%f")[:-4]
        values = [
            ts,
            payload.get("primary_str", ""),
            payload.get("secondary_str", ""),
            payload.get("freq_str", ""),
            payload.get("level_str", ""),
            payload.get("mode", "SER"),
            payload.get("tol_str", ""),
            payload.get("sec_tol_str", ""),
        ]

        if passed is True:
            bg = QColor("#11291e")
            fg = QColor("#4ade80")
        elif passed is False:
            bg = QColor("#2d1418")
            fg = QColor("#f87171")
        else:
            bg = QColor("#141821")
            fg = QColor("#e2e8f0")

        for col, text in enumerate(values):
            item = QTableWidgetItem(text)
            item.setBackground(bg)
            item.setForeground(fg if col in (1, 2, 6, 7) else QColor("#cbd5e1"))
            self.setItem(row, col, item)

        self.scrollToBottom()

    def clear_history(self):
        self.setRowCount(0)
        self._row_payloads.clear()

    def _open_context_menu(self, pos):
        row = self.rowAt(pos.y())
        if row < 0 or row >= len(self._row_payloads):
            return
        menu = QMenu(self)
        action = QAction("Set alert from selected measure", self)
        action.triggered.connect(lambda: self.set_alert_requested.emit(self._row_payloads[row]))
        menu.addAction(action)
        menu.exec(self.viewport().mapToGlobal(pos))
