
import math
import numpy as np
import pyqtgraph as pg
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QCheckBox, QComboBox, QDoubleSpinBox, QFormLayout, QGroupBox,
    QHBoxLayout, QLabel, QMainWindow, QMessageBox, QPushButton,
    QSplitter, QTabWidget, QTreeWidget, QTreeWidgetItem, QVBoxLayout, QWidget
)

from lcr_studio.hardware.serial_worker import SerialWorker
from lcr_studio.ui.themes.stylesheet import DARK_STYLESHEET
from lcr_studio.ui.widgets.history_table import HistoryTable
from lcr_studio.ui.widgets.readout_panel import ReadoutPanel
from lcr_studio.ui.widgets.vector_scope import VectorScope


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LCR Studio — RP2354B Precision Impedance Station")
        self.resize(1440, 880)
        self.setStyleSheet(DARK_STYLESHEET)

        self.worker = SerialWorker(self)
        self.worker.measurement_received.connect(self._on_measurement)
        self.worker.connection_changed.connect(self._on_connection_changed)
        self.worker.error_occurred.connect(self._on_serial_error)

        self._recording = True
        self._sample_idx = []
        self._z_hist = []
        self._phase_hist = []
        self._r_hist = []
        self._x_hist = []
        self._waterfall_buf = np.zeros((40, 80))

        self._build_ui()
        self._refresh_ports()

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root_layout = QVBoxLayout(central)
        root_layout.setContentsMargins(8, 8, 8, 8)

        self.tabs = QTabWidget()
        root_layout.addWidget(self.tabs)

        meas_tab = QWidget()
        meas_layout = QHBoxLayout(meas_tab)
        splitter = QSplitter(Qt.Horizontal)
        meas_layout.addWidget(splitter)

        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 4, 0)

        top_bar = QHBoxLayout()
        self.readout = ReadoutPanel()
        top_bar.addWidget(self.readout, stretch=3)

        right_top_col = QVBoxLayout()
        conn_box = QGroupBox("RP2354B USB")
        conn_layout = QVBoxLayout(conn_box)
        port_row = QHBoxLayout()
        self.port_combo = QComboBox()
        self.refresh_btn = QPushButton("↻")
        self.refresh_btn.setFixedWidth(30)
        self.refresh_btn.clicked.connect(self._refresh_ports)
        port_row.addWidget(self.port_combo)
        port_row.addWidget(self.refresh_btn)
        conn_layout.addLayout(port_row)

        self.connect_btn = QPushButton("Connect")
        self.connect_btn.setObjectName("connectBtn")
        self.connect_btn.setProperty("connected", "false")
        self.connect_btn.clicked.connect(self._toggle_connection)
        conn_layout.addWidget(self.connect_btn)

        self.status_lbl = QLabel("Awaiting Hardware")
        self.status_lbl.setStyleSheet("color: #94a3b8; font-size: 11px;")
        conn_layout.addWidget(self.status_lbl)
        right_top_col.addWidget(conn_box)

        scope_box = QGroupBox("V/I Phasor Scope")
        scope_l = QVBoxLayout(scope_box)
        scope_l.setContentsMargins(4, 6, 4, 4)
        self.vector_scope = VectorScope()
        scope_l.addWidget(self.vector_scope)
        right_top_col.addWidget(scope_box)

        top_bar.addLayout(right_top_col, stretch=1)
        left_layout.addLayout(top_bar)

        stim_box = QGroupBox("DDS Excitation & Equivalent Circuit")
        stim_layout = QHBoxLayout(stim_box)
        self.freq_combo = QComboBox()
        self.freq_combo.addItems(["100 Hz", "120 Hz", "1 kHz", "10 kHz", "100 kHz", "250 kHz"])
        self.freq_combo.setCurrentText("10 kHz")
        self.level_combo = QComboBox()
        self.level_combo.addItems(["0.1 Vrms", "0.25 Vrms", "0.5 Vrms", "1.0 Vrms"])
        self.level_combo.setCurrentText("0.5 Vrms")
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["SER", "PAR"])
        self.bias_spin = QDoubleSpinBox()
        self.bias_spin.setRange(-5.0, 5.0)
        self.bias_spin.setSingleStep(0.1)
        self.bias_spin.setSuffix(" V DC")

        for w in (self.freq_combo, self.level_combo, self.mode_combo, self.bias_spin):
            if isinstance(w, QComboBox):
                w.currentIndexChanged.connect(self._push_stimulus_config)
            else:
                w.valueChanged.connect(self._push_stimulus_config)

        stim_layout.addWidget(QLabel("Freq:"))
        stim_layout.addWidget(self.freq_combo)
        stim_layout.addWidget(QLabel("Level:"))
        stim_layout.addWidget(self.level_combo)
        stim_layout.addWidget(QLabel("Mode:"))
        stim_layout.addWidget(self.mode_combo)
        stim_layout.addWidget(QLabel("Bias:"))
        stim_layout.addWidget(self.bias_spin)
        left_layout.addWidget(stim_box)

        tol_group = QGroupBox("Tolerance Alerts and Component Binning")
        tol_layout = QVBoxLayout(tol_group)
        self.alert_rules = {}
        for comp, unit_list, default_val in [
            ("Resistance (R)", ["Ω", "kΩ", "MΩ"], 1000.0),
            ("Capacitance (C)", ["pF", "nF", "µF"], 1.0),
            ("Inductance (L)", ["nH", "µH", "mH"], 10.0),
        ]:
            sub = QGroupBox(comp)
            sub_l = QHBoxLayout(sub)
            en = QCheckBox("Alert")
            nom = QDoubleSpinBox()
            nom.setRange(0.0001, 1e6)
            nom.setDecimals(4)
            nom.setValue(default_val)
            unit = QComboBox()
            unit.addItems(unit_list)
            unit.setCurrentIndex(1)
            pct = QDoubleSpinBox()
            pct.setRange(0.01, 100.0)
            pct.setValue(5.0)
            pct.setSuffix(" %")
            ign = QCheckBox("Ignore")
            sub_l.addWidget(en)
            sub_l.addWidget(nom)
            sub_l.addWidget(unit)
            sub_l.addWidget(QLabel("+/-"))
            sub_l.addWidget(pct)
            sub_l.addWidget(ign)
            tol_layout.addWidget(sub)
            self.alert_rules[comp[0]] = {"enabled": en, "nominal": nom, "unit": unit, "pct": pct, "ignore": ign}

        left_layout.addWidget(tol_group)
        splitter.addWidget(left_widget)

        right_splitter = QSplitter(Qt.Vertical)
        log_container = QWidget()
        log_layout = QVBoxLayout(log_container)
        log_layout.setContentsMargins(4, 0, 0, 0)

        self.history_table = HistoryTable()
        self.history_table.set_alert_requested.connect(self._apply_alert_from_row)
        log_layout.addWidget(self.history_table)

        ctrl_row = QHBoxLayout()
        self.rec_btn = QPushButton("● Recording")
        self.rec_btn.setCheckable(True)
        self.rec_btn.setChecked(True)
        self.rec_btn.setStyleSheet("color: #f87171;")
        self.rec_btn.clicked.connect(self._toggle_record)
        self.clear_btn = QPushButton("Clear Log")
        self.clear_btn.clicked.connect(self.history_table.clear_history)
        ctrl_row.addWidget(self.rec_btn)
        ctrl_row.addStretch()
        ctrl_row.addWidget(self.clear_btn)
        log_layout.addLayout(ctrl_row)
        right_splitter.addWidget(log_container)

        pg.setConfigOptions(antialias=True)
        self.plot_tabs = QTabWidget()

        self.bode_plot = pg.PlotWidget(title="Impedance |Z| (Cyan) & Phase θ (Amber)")
        self.bode_plot.setBackground("#090c10")
        self.bode_plot.showGrid(x=True, y=True, alpha=0.25)
        self.bode_plot.setLabel("left", "|Z|", units="Ω")
        self.z_curve = self.bode_plot.plot(pen=pg.mkPen("#38bdf8", width=2))
        self.phase_curve = self.bode_plot.plot(pen=pg.mkPen("#f59e0b", width=1.5, style=Qt.DashLine))
        self.plot_tabs.addTab(self.bode_plot, "Bode & Phase Trace")

        self.nyquist_plot = pg.PlotWidget(title="Nyquist Complex Impedance Plane (R vs -X)")
        self.nyquist_plot.setBackground("#090c10")
        self.nyquist_plot.showGrid(x=True, y=True, alpha=0.25)
        self.nyquist_plot.setLabel("left", "-Reactance (-X)", units="Ω")
        self.nyquist_plot.setLabel("bottom", "Resistance (R)", units="Ω")
        self.nyquist_curve = self.nyquist_plot.plot(pen=pg.mkPen("#10b981", width=2), symbol="o", symbolSize=5, symbolBrush="#34d399")
        self.plot_tabs.addTab(self.nyquist_plot, "Nyquist Plane")

        self.waterfall_view = pg.PlotWidget(title="2D Sweep Spectrogram / Resonance Waterfall")
        self.waterfall_view.setBackground("#090c10")
        self.waterfall_img = pg.ImageItem()
        self.waterfall_img.setLookupTable(pg.colormap.get("viridis").getLookupTable())
        self.waterfall_view.addItem(self.waterfall_img)
        self.plot_tabs.addTab(self.waterfall_view, "2D Waterfall Heatmap")

        right_splitter.addWidget(self.plot_tabs)
        right_splitter.setSizes([470, 320])

        splitter.addWidget(right_splitter)
        splitter.setSizes([580, 840])
        self.tabs.addTab(meas_tab, "Measurements & Sorter")

        setup_tab = QWidget()
        setup_layout = QHBoxLayout(setup_tab)
        self.inst_tree = QTreeWidget()
        self.inst_tree.setHeaderLabels(["Instrument / Channel", "Address / Interface", "Status"])
        root_dev = QTreeWidgetItem(["RP2354B Precision LCR Station", "USB-CDC High-Speed", "Ready"])
        for ch in [
            "DDS Excitation Synthesizer (10 Hz – 250 kHz)",
            "Programmable Gain TIA Current Sensor",
            "24-bit Dual-Channel Simultaneous IQ ADC",
            "DC Bias Voltage Source (-5.0 V to +5.0 V)",
        ]:
            root_dev.addChild(QTreeWidgetItem([ch, "RP2354B Core", "Active"]))
        self.inst_tree.addTopLevelItem(root_dev)
        self.inst_tree.expandAll()
        setup_layout.addWidget(self.inst_tree, stretch=1)

        seq_box = QGroupBox("Automated Frequency & Bias Step Sequence")
        seq_form = QFormLayout(seq_box)
        self.start_freq = QDoubleSpinBox(); self.start_freq.setRange(10, 250000); self.start_freq.setValue(100); self.start_freq.setSuffix(" Hz")
        self.stop_freq = QDoubleSpinBox(); self.stop_freq.setRange(10, 250000); self.stop_freq.setValue(100000); self.stop_freq.setSuffix(" Hz")
        self.num_pts = QDoubleSpinBox(); self.num_pts.setDecimals(0); self.num_pts.setRange(5, 500); self.num_pts.setValue(50)
        seq_form.addRow("Start Frequency:", self.start_freq)
        seq_form.addRow("Stop Frequency:", self.stop_freq)
        seq_form.addRow("Sweep Points:", self.num_pts)
        setup_layout.addWidget(seq_box, stretch=1)
        self.tabs.addTab(setup_tab, "Instrument & Sweep Setup")

    def _refresh_ports(self):
        self.port_combo.clear()
        ports = SerialWorker.list_available_ports()
        if ports:
            self.port_combo.addItems(ports)
        else:
            self.port_combo.addItem("No USB Device")

    def _toggle_connection(self):
        if self.connect_btn.property("connected") == "true":
            self.worker.disconnect_device()
        else:
            port = self.port_combo.currentText()
            if not port or port == "No USB Device":
                QMessageBox.warning(self, "No RP2354B Found", "Connect your RP2354B LCR station via USB and click Refresh (↻).")
                return
            self.worker.connect_device(port)
            self._push_stimulus_config()

    def _on_connection_changed(self, connected: bool, status: str):
        self.connect_btn.setProperty("connected", "true" if connected else "false")
        self.connect_btn.style().unpolish(self.connect_btn)
        self.connect_btn.style().polish(self.connect_btn)
        self.connect_btn.setText("Disconnect" if connected else "Connect")
        self.status_lbl.setText(status)

    def _on_serial_error(self, msg: str):
        self.status_lbl.setText("USB Error")
        QMessageBox.critical(self, "Hardware Communication Error", msg)

    def _push_stimulus_config(self):
        f_txt = self.freq_combo.currentText().replace(" kHz", "e3").replace(" Hz", "")
        freq_hz = float(f_txt)
        lvl_v = float(self.level_combo.currentText().replace(" Vrms", ""))
        mode = self.mode_combo.currentText()
        self.worker.configure_measurement(freq_hz, lvl_v, self.bias_spin.value(), mode)

    def _toggle_record(self):
        self._recording = self.rec_btn.isChecked()
        self.rec_btn.setText("● Recording" if self._recording else "❚❚ Paused")

    def _apply_alert_from_row(self, payload: dict):
        sym = payload.get("symbol", "C")
        if sym in self.alert_rules:
            rule = self.alert_rules[sym]
            rule["enabled"].setChecked(True)
            rule["nominal"].setValue(payload.get("raw_scaled", 1.0))

    def _on_measurement(self, data: dict):
        freq_hz = max(data["freq_hz"], 1.0)
        r_ohm = data["r_ohm"]
        x_ohm = data["x_ohm"]
        omega = 2.0 * math.pi * freq_hz
        z_mag = math.hypot(r_ohm, x_ohm)
        theta_deg = math.degrees(math.atan2(x_ohm, max(abs(r_ohm), 1e-9)))
        q_factor = abs(x_ohm) / max(abs(r_ohm), 1e-9)
        d_factor = 1.0 / max(q_factor, 1e-9)

        if x_ohm < -1e-6:
            sym = "C"
            c_f = -1.0 / (omega * x_ohm)
            prim_str, scaled, _ = self._format_unit(c_f, [("pF", 1e-12), ("nF", 1e-9), ("µF", 1e-6)])
        elif x_ohm > 1e-6:
            sym = "L"
            l_h = x_ohm / omega
            prim_str, scaled, _ = self._format_unit(l_h, [("nH", 1e-9), ("µH", 1e-6), ("mH", 1e-3)])
        else:
            sym = "R"
            prim_str, scaled, _ = self._format_unit(r_ohm, [("Ω", 1.0), ("kΩ", 1e3), ("MΩ", 1e6)])

        sec_str = f"R={r_ohm:.3f}Ω" if sym != "R" else f"X={x_ohm:.3f}Ω"
        freq_str = f"{freq_hz/1000:.1f}kHz" if freq_hz >= 1000 else f"{freq_hz:.0f}Hz"
        lvl_str = f"{data['level_v']:.2f}Vrms"

        passed = None
        tol_str = ""
        rule = self.alert_rules.get(sym)
        if rule and rule["ignore"].isChecked():
            return
        if rule and rule["enabled"].isChecked():
            nom = rule["nominal"].value()
            if nom > 0:
                err_pct = abs(scaled - nom) / nom * 100.0
                tol_str = f"{err_pct:.1f}%"
                passed = err_pct <= rule["pct"].value()

        self.readout.update_reading(
            sym, prim_str, sec_str, freq_str, lvl_str, data["mode"],
            tol_text=f"TOL: {tol_str or 'N/A'}", passed=passed,
            q_val=f"{q_factor:.2f}", d_val=f"{d_factor:.4f}",
            theta_val=f"{theta_deg:+.1f}°", z_val=f"{z_mag:.2f}Ω"
        )
        self.vector_scope.set_vector(theta_deg, min(1.0, z_mag / 10000.0))

        if self._recording:
            self.history_table.add_measurement({
                "symbol": sym,
                "raw_scaled": scaled,
                "primary_str": f"{sym} {prim_str}",
                "secondary_str": sec_str,
                "freq_str": freq_str,
                "level_str": lvl_str,
                "mode": data["mode"],
                "tol_str": tol_str,
                "sec_tol_str": f"{theta_deg:+.1f}°",
            }, passed)

        self._sample_idx.append(len(self._z_hist) + 1)
        self._z_hist.append(z_mag)
        self._phase_hist.append(theta_deg)
        self._r_hist.append(r_ohm)
        self._x_hist.append(-x_ohm)

        if len(self._z_hist) > 250:
            self._sample_idx = self._sample_idx[-250:]
            self._z_hist = self._z_hist[-250:]
            self._phase_hist = self._phase_hist[-250:]
            self._r_hist = self._r_hist[-250:]
            self._x_hist = self._x_hist[-250:]

        self.z_curve.setData(self._sample_idx, self._z_hist)
        self.phase_curve.setData(self._sample_idx, self._phase_hist)
        self.nyquist_curve.setData(self._r_hist, self._x_hist)

        self._waterfall_buf = np.roll(self._waterfall_buf, -1, axis=0)
        row_sig = np.exp(-((np.linspace(-1, 1, 80) - (theta_deg / 90.0)) ** 2) / 0.08) * min(z_mag, 5000.0)
        self._waterfall_buf[-1, :] = row_sig
        self.waterfall_img.setImage(self._waterfall_buf.T, autoLevels=True)

    @staticmethod
    def _format_unit(val: float, scales: list[tuple[str, float]]) -> tuple[str, float, str]:
        for unit, factor in scales:
            scaled = val / factor
            if scaled < 1000.0 or unit == scales[-1][0]:
                return f"{scaled:.3f}{unit}", scaled, unit
        return f"{val:.3g}", val, ""
