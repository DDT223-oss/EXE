from lcr_studio.core.ring_buffer import RingBuffer
def test_rb():
    rb = RingBuffer(2); rb.push(1); rb.push(2); rb.push(3)
    assert rb.values() == [2, 3]
