def set_pga_gain_cmd(gain: int) -> bytes: return f'PGA:GAIN {gain}\n'.encode()
