def settling_delay_s(freq_hz: float) -> float: return max(3.0 / max(freq_hz, 1.0), 0.005)
