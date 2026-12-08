from lcr_studio.hardware.crc import crc16_ccitt
def test_crc(): assert crc16_ccitt(b'123456789') == 0x29B1
