def parse_scpi(cmd: str):
    parts = cmd.strip().split()
    return (parts[0].upper(), parts[1:]) if parts else ('', [])
