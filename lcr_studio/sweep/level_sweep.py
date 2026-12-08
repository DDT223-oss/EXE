import numpy as np
class LevelSweep:
    def __init__(self, v_start=0.05, v_stop=1.0, pts=20): self.levels = np.linspace(v_start, v_stop, pts)
