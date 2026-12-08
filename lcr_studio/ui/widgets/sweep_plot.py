import pyqtgraph as pg
import numpy as np

class SweepPlotWidget(pg.PlotWidget):
    def __init__(self):
        super().__init__(title="Impedance Frequency Sweep (|Z| vs Frequency)")
        self.setBackground("#141a22")
        self.setLogMode(x=True, y=True)
        self.showGrid(x=True, y=True, alpha=0.25)
        self.setLabel("bottom", "Frequency", units="Hz")
        self.setLabel("left", "|Z|", units="Ω")
        self.curve = self.plot(pen=pg.mkPen("#00e5ff", width=2))

    def set_sweep_data(self, freqs: np.ndarray, z_vals: list[complex]):
        mags = np.abs(np.array(z_vals))
        self.curve.setData(freqs, np.maximum(mags, 1e-6))
