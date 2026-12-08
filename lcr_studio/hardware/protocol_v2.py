import struct
from .crc import crc16_ccitt
def pack_frame(cmd_id: int, payload: bytes) -> bytes:
    body = bytes([0xAA, 0x55, cmd_id, len(payload)]) + payload
    return body + struct.pack('<H', crc16_ccitt(body))
