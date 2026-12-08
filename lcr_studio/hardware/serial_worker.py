
import struct
import time
import serial
import serial.tools.list_ports
from PySide6.QtCore import QThread, Signal


class SerialWorker(QThread):
    measurement_received = Signal(dict)
    connection_changed = Signal(bool, str)
    error_occurred = Signal(str)

    SYNC_WORD = b"\xAA\x55"

    def __init__(self, parent=None):
        super().__init__(parent)
        self._port_name = ""
        self._baudrate = 921600
        self._running = False
        self._ser = None
        self._pending_config = None

    @staticmethod
    def list_available_ports() -> list[str]:
        return [p.device for p in serial.tools.list_ports.comports()]

    def connect_device(self, port_name: str, baudrate: int = 921600):
        self._port_name = port_name
        self._baudrate = baudrate
        if not self.isRunning():
            self._running = True
            self.start()

    def disconnect_device(self):
        self._running = False
        if self._ser and self._ser.is_open:
            try:
                self._ser.close()
            except Exception:
                pass
        self.connection_changed.emit(False, "Disconnected")

    def configure_measurement(self, freq_hz: float, level_v: float, bias_v: float, mode: str):
        mode_code = 0 if mode == "SER" else 1
        # Frame: SYNC(2) | CMD_CFG(0x01) | freq(f32) | level(f32) | bias(f32) | mode(u8)
        payload = struct.pack("<BfffB", 0x01, float(freq_hz), float(level_v), float(bias_v), mode_code)
        crc = self._crc16(payload)
        self._pending_config = self.SYNC_WORD + payload + struct.pack("<H", crc)

    @staticmethod
    def _crc16(data: bytes) -> int:
        crc = 0xFFFF
        for b in data:
            crc ^= b << 8
            for _ in range(8):
                crc = ((crc << 1) ^ 0x1021) & 0xFFFF if (crc & 0x8000) else (crc << 1) & 0xFFFF
        return crc

    def run(self):
        if not self._port_name:
            self.error_occurred.emit("No COM/USB port selected.")
            self.connection_changed.emit(False, "No Port")
            return

        try:
            self._ser = serial.Serial(self._port_name, self._baudrate, timeout=0.1)
            self._ser.reset_input_buffer()
            self.connection_changed.emit(True, f"Connected ({self._port_name})")
        except Exception as exc:
            self.error_occurred.emit(f"Failed to open {self._port_name}: {exc}")
            self.connection_changed.emit(False, "Error")
            return

        rx_buf = bytearray()
        # Packet format from RP2354B: SYNC(2) | TYPE(0x10) | freq(f32) | r_ohm(f32) | x_ohm(f32) | v_rms(f32) | mode(u8) | CRC16(2) = 22 bytes
        PACKET_LEN = 22

        while self._running and self._ser and self._ser.is_open:
            try:
                if self._pending_config:
                    self._ser.write(self._pending_config)
                    self._pending_config = None

                chunk = self._ser.read(64)
                if chunk:
                    rx_buf.extend(chunk)

                while len(rx_buf) >= PACKET_LEN:
                    idx = rx_buf.find(self.SYNC_WORD)
                    if idx == -1:
                        rx_buf.clear()
                        break
                    if idx > 0:
                        del rx_buf[:idx]
                    if len(rx_buf) < PACKET_LEN:
                        break

                    frame = bytes(rx_buf[:PACKET_LEN])
                    del rx_buf[:PACKET_LEN]

                    body = frame[2:-2]
                    rx_crc = struct.unpack("<H", frame[-2:])[0]
                    if self._crc16(body) != rx_crc:
                        continue

                    pkt_type, freq_hz, r_ohm, x_ohm, v_rms, mode_code = struct.unpack("<BffffB", body)
                    if pkt_type == 0x10:
                        self.measurement_received.emit({
                            "freq_hz": freq_hz,
                            "r_ohm": r_ohm,
                            "x_ohm": x_ohm,
                            "level_v": v_rms,
                            "mode": "SER" if mode_code == 0 else "PAR",
                        })
            except Exception as exc:
                self.error_occurred.emit(f"USB Serial read error: {exc}")
                break

        self.disconnect_device()
