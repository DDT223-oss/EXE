class UndoStack:
    def __init__(self): self.stack = []
    def push(self, state): self.stack.append(state)
    def pop(self): return self.stack.pop() if self.stack else None
