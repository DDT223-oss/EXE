from collections import deque
class CommandQueue:
    def __init__(self): self.q = deque()
    def put(self, cmd): self.q.append(cmd)
    def pop(self): return self.q.popleft() if self.q else None
