class BatchRunner:
    def run_all(self, jobs): return [j() for j in jobs]
