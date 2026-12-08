class TaskScheduler:
    def __init__(self): self.tasks = []
    def schedule(self, fn): self.tasks.append(fn)
