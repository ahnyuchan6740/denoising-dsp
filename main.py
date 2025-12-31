import numpy as np
import matplotlib.pyplot as plt
import os

from fir_filter import apply_fir_filter
from iir_filter import apply_iir_filter

# -----------------------------
# 1. Preparing a folder 
# -----------------------------
if not os.path.exists("results"):
    os.makedirs("results")

# -----------------------------
# 2. Parameters
# -----------------------------
fs = 1000          # sampling frequency (Hz)
t = np.arange(0, 1.0, 1/fs)
f_signal = 5       # signal frequency (Hz)

# -----------------------------
# 3. Creating a clear signal
# -----------------------------
clean_signal = np.sin(2 * np.pi * f_signal * t)

# -----------------------------
# 4. Adding a noise
# -----------------------------
noise = 0.5 * np.random.randn(len(t))
noisy_signal = clean_signal + noise

# -----------------------------
# 5. Applying FIR / IIR filters
# -----------------------------
cutoff_freq = 10

fir_output = apply_fir_filter(
    noisy_signal,
    fs=fs,
    cutoff_freq=cutoff_freq,
    order=51
)

iir_output = apply_iir_filter(
    noisy_signal,
    fs=fs,
    cutoff_freq=cutoff_freq,
    order=4
)

# -----------------------------
# 6. Saving graphs
# -----------------------------
plt.figure()
plt.plot(t, clean_signal)
plt.title("Clean Signal")
plt.savefig("results/clean_signal.png")
plt.close()

plt.figure()
plt.plot(t, noisy_signal)
plt.title("Noisy Signal")
plt.savefig("results/noisy_signal.png")
plt.close()

plt.figure()
plt.plot(t, fir_output)
plt.title("FIR Filter Output")
plt.savefig("results/fir_output.png")
plt.close()

plt.figure()
plt.plot(t, iir_output)
plt.title("IIR Filter Output")
plt.savefig("results/iir_output.png")
plt.close()

print("All signals processed and saved in 'results/' folder.")
