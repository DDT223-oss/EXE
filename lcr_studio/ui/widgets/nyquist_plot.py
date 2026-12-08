import pyqtgraph as pg
class NyquistPlotWidget(pg.PlotWidget):
    def __init__(self): super().__init__(title='Nyquist (-X vs R)')
