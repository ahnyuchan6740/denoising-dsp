from scipy import signal

def apply_iir_filter(noisy_signal, fs, cutoff_freq, order):
    """
    Applies an IIR Butterworth low-pass filter to the input signal.
    
    Parameters:
    noisy_signal : input noisy signal
    fs           : sampling frequency (Hz)
    cutoff_freq  : cutoff frequency (Hz)
    order        : filter order
    
    Returns:
    filtered_signal : IIR filtered signal
    """
    
    # Design Butterworth IIR filter
    b, a = signal.butter(
        order,
        cutoff_freq,
        btype='low',
        fs=fs
    )
    
    # Apply IIR filter
    filtered_signal = signal.lfilter(b, a, noisy_signal)
    
    return filtered_signal
