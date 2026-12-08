def parse_csv_packet(line: str) -> dict:
    parts = [p.strip() for p in line.strip().split(',')]
    if len(parts) < 3: raise ValueError('Incomplete packet')
    return {'freq': float(parts[0]), 'r': float(parts[1]), 'x': float(parts[2])}
