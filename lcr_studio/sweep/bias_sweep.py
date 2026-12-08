import numpy as np
class BiasSweep:
    def __init__(self, b_start=0.0, b_stop=5.0, pts=20): self.biases = np.linspace(b_start, b_stop, pts)
