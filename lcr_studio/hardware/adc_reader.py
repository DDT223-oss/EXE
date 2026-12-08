import numpy as np
def adc_codes_to_volts(codes: np.ndarray, vref: float = 3.3, bits: int = 12) -> np.ndarray:
    return (codes / ((1 << bits) - 1)) * vref
