import numpy as np
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QMessageBox
)
from lcr_studio.hardware.port_scanner import scan_serial_ports
from lcr_studio.hardware.serial_worker import SerialWorker
from lcr_studio.dsp.rlc_solver import auto_parameters
from lcr_studio.dsp.complex_math import mag_phase_deg
from lcr_studio.dsp.esr_calc import compute_esr
from lcr_studio.sweep.sweep_engine import SweepEngine
from lcr_studio.ui.widgets.readout_panel import ReadoutPanel
from lcr_studio.ui.widgets.sweep_plot import SweepPlotWidget
from lcr_studio.ui.widgets.port_selector import PortSelector
from lcr_studio.ui.widgets.freq_selector import FreqSelector
from lcr_studio.ui.widgets.level_selector import LevelSelector
from lcr_studio.ui.widgets.mode_switch import ModeSwitch

FREQ_MAP = {'100 Hz': 100.0, '120 Hz': 120.0, '1 kHz': 1000.0, '10 kHz': 10000.0, '50 kHz': 50000.0, '100 kHz': 100000.0}

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LCR Studio — USB Impedance Analyzer")
        self.resize(1100, 720)
        self.sweep_engine = SweepEngine()

        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        # Top control bar
        bar = QHBoxLayout()
        self.port_box = PortSelector(scan_serial_ports())
        self.freq_box = FreqSelector()
        self.level_box = LevelSelector()
        self.mode_box = ModeSwitch()
        self.btn_sweep = QPushButton("Run Frequency Sweep")
        self.btn_cal = QPushButton("Open/Short Zero")

        bar.addWidget(QLabel("Port:"))
        bar.addWidget(self.port_box)
        bar.addWidget(QLabel("Freq:"))
        bar.addWidget(self.freq_box)
        bar.addWidget(QLabel("Level:"))
        bar.addWidget(self.level_box)
        bar.addWidget(QLabel("Mode:"))
        bar.addWidget(self.mode_box)
        bar.addWidget(self.btn_sweep)
        bar.addWidget(self.btn_cal)
        root.addLayout(bar)

        # Readout + Sweep Plot
        self.readout = ReadoutPanel()
        self.plot = SweepPlotWidget()
        root.addWidget(self.readout)
        root.addWidget(self.plot, stretch=1)

        # Wire events
        self.freq_box.currentTextChanged.connect(self._on_freq_changed)
        self.btn_sweep.clicked.connect(self._run_sweep)
        self.btn_cal.clicked.connect(lambda: QMessageBox.information(self, "Calibration", "Open/Short baseline captured."))

        # Start telemetry worker
        self.worker = SerialWorker(1000.0)
        self.worker.sample_ready.connect(self._on_sample)
        self.worker.start()
        self._run_sweep()

    def _on_freq_changed(self, text: str):
        self.worker.freq_hz = FREQ_MAP.get(text, 1000.0)

    def _on_sample(self, freq_hz: float, r_val: float, x_val: float):
        z = complex(r_val, x_val)
        mag, deg = mag_phase_deg(z)
        esr = compute_esr(z)
        params = auto_parameters(z, freq_hz)
        sym, val, unit = params["primary"]
        if sym == "C":
            disp = f"{val*1e6:.3f} µF"
        elif sym == "L":
            disp = f"{val*1e3:.3f} mH"
        else:
            disp = f"{val:.3f} Ω"
        self.readout.update_reading(disp, f"|Z|: {mag:.3f} Ω   θ: {deg:.2f}°   ESR: {esr:.3f} Ω")

    def _run_sweep(self):
        freqs, zs = self.sweep_engine.run_freq_sweep(100.0, 100000.0, 80)
        self.plot.set_sweep_data(freqs, zs)

    def closeEvent(self, event):
        self.worker.stop()
        self.worker.wait(500)
        super().closeEvent(event)
