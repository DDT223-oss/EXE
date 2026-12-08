from .lock_in import lock_in_demod
def demodulate_iq(v_sig, i_sig, fs, f0):
    return lock_in_demod(v_sig, fs, f0), lock_in_demod(i_sig, fs, f0)
