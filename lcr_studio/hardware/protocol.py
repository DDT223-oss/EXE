def cmd_set_freq(hz: float) -> str: return f'FREQ {hz:.3f}\n'
def cmd_set_level(v: float) -> str: return f'LEVL {v:.3f}\n'
def cmd_measure() -> str: return 'MEAS?\n'
