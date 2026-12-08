def set_dds_cmd(freq_hz: float) -> bytes: return f'DDS:FREQ {freq_hz:.3f}\n'.encode()
