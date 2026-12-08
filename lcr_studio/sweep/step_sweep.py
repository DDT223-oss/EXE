class StepSweep:
    def __init__(self, start, stop, step): self.values = [start + i*step for i in range(int((stop-start)/step)+1)]
