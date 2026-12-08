import time
class Watchdog:
    def __init__(self, timeout_s=2.0): self.timeout_s = timeout_s; self.last = time.time()
    def kick(self): self.last = time.time()
    def expired(self): return (time.time() - self.last) > self.timeout_s
