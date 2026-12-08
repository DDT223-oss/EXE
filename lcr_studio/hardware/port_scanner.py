from serial.tools import list_ports
def scan_serial_ports():
    ports = [p.device for p in list_ports.comports()]
    return ['SIMULATOR'] + ports
