
DARK_STYLESHEET = """
QMainWindow, QWidget {
    background-color: #12151c;
    color: #e2e8f0;
    font-family: "Segoe UI", "Inter", sans-serif;
    font-size: 12px;
}
QGroupBox {
    background-color: #181c26;
    border: 1px solid #2a3142;
    border-radius: 6px;
    margin-top: 10px;
    padding-top: 10px;
    font-weight: 600;
    color: #94a3b8;
}
QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 4px;
}
QPushButton {
    background-color: #222836;
    border: 1px solid #334155;
    border-radius: 4px;
    padding: 5px 12px;
    color: #f1f5f9;
    font-weight: 600;
}
QPushButton:hover {
    background-color: #2d3548;
    border-color: #38bdf8;
}
QPushButton:pressed {
    background-color: #1e293b;
}
QPushButton#connectBtn[connected="true"] {
    background-color: #14532d;
    border-color: #22c55e;
    color: #bbf7d0;
}
QComboBox, QLineEdit, QDoubleSpinBox, QSpinBox {
    background-color: #0f1218;
    border: 1px solid #334155;
    border-radius: 4px;
    padding: 4px 8px;
    color: #f8fafc;
}
QComboBox:focus, QLineEdit:focus, QDoubleSpinBox:focus {
    border-color: #38bdf8;
}
QTableWidget {
    background-color: #0f1218;
    alternate-background-color: #141821;
    gridline-color: #1e2533;
    border: 1px solid #2a3142;
    selection-background-color: #1e3a5f;
    color: #e2e8f0;
}
QHeaderView::section {
    background-color: #1a202c;
    color: #94a3b8;
    padding: 5px;
    border: none;
    border-right: 1px solid #2a3142;
    border-bottom: 1px solid #2a3142;
    font-weight: 600;
}
QTabWidget::pane {
    border: 1px solid #2a3142;
    background-color: #141821;
}
QTabBar::tab {
    background-color: #181c26;
    color: #94a3b8;
    padding: 6px 14px;
    border: 1px solid #2a3142;
    border-bottom: none;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
}
QTabBar::tab:selected {
    background-color: #1e2533;
    color: #38bdf8;
    font-weight: 600;
}
QTreeWidget {
    background-color: #0f1218;
    border: 1px solid #2a3142;
    color: #cbd5e1;
}
QCheckBox {
    spacing: 6px;
    color: #cbd5e1;
}
QCheckBox::indicator {
    width: 14px;
    height: 14px;
    border-radius: 3px;
    border: 1px solid #475569;
    background-color: #0f1218;
}
QCheckBox::indicator:checked {
    background-color: #0284c7;
    border-color: #38bdf8;
}
"""

DARK_QSS = DARK_STYLESHEET
LIGHT_QSS = DARK_STYLESHEET
