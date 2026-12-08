class PluginLoader:
    def __init__(self): self.plugins = []
    def register(self, p): self.plugins.append(p)
