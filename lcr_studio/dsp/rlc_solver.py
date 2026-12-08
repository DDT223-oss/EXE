from .equivalent_circuit import solve_series_rlc
def auto_parameters(z: complex, freq_hz: float) -> dict:
    p = solve_series_rlc(z, freq_hz)
    if z.imag < -1.0:
        p['primary'] = ('C', p['C'], 'F')
    elif z.imag > 1.0:
        p['primary'] = ('L', p['L'], 'H')
    else:
        p['primary'] = ('R', p['R'], 'Ω')
    return p
