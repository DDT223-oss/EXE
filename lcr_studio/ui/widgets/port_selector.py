from PySide6.QtWidgets import QComboBox
class PortSelector(QComboBox):
    def __init__(self, ports): super().__init__(); self.addItems(ports)
