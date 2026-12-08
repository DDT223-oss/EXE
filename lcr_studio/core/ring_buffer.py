from collections import deque
class RingBuffer:
    def __init__(self, maxlen=1000): self.buf = deque(maxlen=maxlen)
    def push(self, x): self.buf.append(x)
    def values(self): return list(self.buf)
