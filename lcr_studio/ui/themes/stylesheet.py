
DARK_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #0b0e14;
    color: #e2e8f0;
    font-family: "Segoe UI", "Inter", sans-serif;
    font-size: 12px;
}
QGroupBox {
    background-color: #131822;
    border: 1px solid #232c3d;
    border-top: 2px solid #2d3a52;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 12px;
    font-weight: 700;
    color: #94a3b8;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 6px;
    color: #38bdf8;
}
QPushButton {
    background-color: #1c2433;
    border: 1px solid #334155;
    border-radius: 4px;
    padding: 5px 12px;
    color: #f1f5f9;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #263147;
    border-color: #38bdf8;
}
QPushButton#connectBtn[connected="true"] {
    background-color: #064e3b;
    border-color: #10b981;
    color: #6ee7b7;
}
QComboBox, QLineEdit, QDoubleSpinBox, QSpinBox {
    background-color: #090c10;
    border: 1px solid #2e3a4e;
    border-radius: 4px;
    padding: 4px 8px;
    color: #f8fafc;
}
QComboBox:focus, QLineEdit:focus, QDoubleSpinBox:focus {
    border-color: #38bdf8;
}
QTableWidget {
    background-color: #090c10;
    alternate-background-color: #0f141d;
    gridline-color: #1b2230;
    border: 1px solid #232c3d;
    selection-background-color: #1d4ed8;
    color: #e2e8f0;
}
QHeaderView::section {
    background-color: #161d29;
    color: #94a3b8;
    padding: 6px;
    border: none;
    border-right: 1px solid #232c3d;
    border-bottom: 1px solid #232c3d;
    font-weight: 700;
}
QTabWidget::pane {
    border: 1px solid #232c3d;
    background-color: #111620;
    border-radius: 4px;
}
QTabBar::tab {
    background-color: #131822;
    color: #64748b;
    padding: 7px 16px;
    border: 1px solid #232c3d;
    border-bottom: none;
    border-top-left-radius: 5px;
    border-top-right-radius: 5px;
    margin-right: 2px;
}
QTabBar::tab:selected {
    background-color: #192130;
    color: #38bdf8;
    border-top: 2px solid #38bdf8;
    font-weight: 700;
}
QTreeWidget {
    background-color: #090c10;
    border: 1px solid #232c3d;
    color: #cbd5e1;
}
QCheckBox::indicator {
    width: 14px;
    height: 14px;
    border-radius: 3px;
    border: 1px solid #475569;
    background-color: #090c10;
}
QCheckBox::indicator:checked {
    background-color: #0284c7;
    border-color: #38bdf8;
}
"""
DARK_QSS = DARK_STYLESHEET
LIGHT_QSS = DARK_STYLESHEET
