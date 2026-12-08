from lcr_studio.export.touchstone_s1p import format_s1p_header
def test_s1p(): assert 'HZ S RI' in format_s1p_header()
