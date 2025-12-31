import numpy as np
from scipy import signal

def apply_fir_filter(noisy_signal, fs, cutoff_freq, order):
    """
    Applies an FIR low-pass filter to the input signal.
    """

    fir_coeff = signal.firwin(
        order,
        cutoff=cutoff_freq,
        fs=fs
    )

    filtered_signal = signal.lfilter(fir_coeff, 1.0, noisy_signal)
    return filtered_signal
