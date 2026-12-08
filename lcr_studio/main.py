import sys
from PySide6.QtWidgets import QApplication
from lcr_studio.ui.main_window import MainWindow
from lcr_studio.ui.themes.theme_manager import ThemeManager

def main() -> int:
    app = QApplication(sys.argv)
    ThemeManager().apply_dark(app)
    win = MainWindow()
    win.show()
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
