from .log_spacing import log_freqs
class FrequencySweep:
    def __init__(self, f_start=100.0, f_stop=100000.0, pts=50):
        self.freqs = log_freqs(f_start, f_stop, pts)
