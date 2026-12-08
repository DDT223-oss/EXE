def set_bias_cmd(volts: float) -> bytes: return f'BIAS:VOLT {volts:.3f}\n'.encode()
