def build_ascii_cmd(opcode: str, *args) -> bytes:
    return (' '.join([opcode] + [str(a) for a in args]) + '\n').encode('ascii')
