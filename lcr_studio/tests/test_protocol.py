from lcr_studio.hardware.protocol import cmd_set_freq
def test_freq(): assert cmd_set_freq(1000) == 'FREQ 1000.000\n'
