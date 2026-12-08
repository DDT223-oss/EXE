import time
class SessionManager:
    def __init__(self):
        self.started_at = time.time()
        self.records = []
    def add(self, item): self.records.append(item)
