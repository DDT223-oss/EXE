class ScalarKalman:
    def __init__(self, q=1e-4, r=1e-2): self.q=q; self.r=r; self.x=None; self.p=1.0
    def update(self, z: float) -> float:
        if self.x is None: self.x = z; return z
        self.p += self.q
        k = self.p / (self.p + self.r)
        self.x += k * (z - self.x)
        self.p *= (1.0 - k)
        return self.x
