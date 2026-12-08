def select_shunt_cmd(idx: int) -> bytes: return f'MUX:SHUNT {idx}\n'.encode()
