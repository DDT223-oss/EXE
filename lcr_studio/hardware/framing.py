class LineFramer:
    def __init__(self): self.buf = bytearray()
    def feed(self, chunk: bytes):
        self.buf.extend(chunk)
        lines = []
        while b'\n' in self.buf:
            idx = self.buf.index(b'\n')
            lines.append(bytes(self.buf[:idx]).decode('utf-8', errors='ignore').strip())
            del self.buf[:idx+1]
        return lines
