from PySide6.QtWidgets import QPlainTextEdit
class ConsoleLog(QPlainTextEdit):
    def __init__(self): super().__init__(); self.setReadOnly(True)
