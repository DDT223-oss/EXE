from .stylesheet import DARK_QSS
class ThemeManager:
    def apply_dark(self, app): app.setStyleSheet(DARK_QSS)
