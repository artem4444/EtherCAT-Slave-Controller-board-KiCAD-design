import numpy as np
import matplotlib.pyplot as plt

# Time axis
fs = 1000  # Sampling frequency (Hz)
t = np.linspace(0, 1, fs, endpoint=False)

# Original clean signal (low frequency sine wave)
signal = np.sin(2 * np.pi * 5 * t)

# Add high frequency noise
noise = 0.4 * np.sin(2 * np.pi * 100 * t)
noisy_signal = signal + noise

# RC Low-pass filter implementation
RC = 1/(2*np.pi*20)  # cutoff frequency ~20 Hz
dt = 1/fs
alpha = dt / (RC + dt)

filtered = np.zeros_like(noisy_signal)
for i in range(1, len(noisy_signal)):
    filtered[i] = filtered[i-1] + alpha * (noisy_signal[i] - filtered[i-1])

# Plot
plt.figure(figsize=(12,6))

plt.subplot(3,1,1)
plt.plot(t, signal, label="Clean Signal")
plt.legend(); plt.grid(True)

plt.subplot(3,1,2)
plt.plot(t, noisy_signal, label="Noisy Signal", color="orange")
plt.legend(); plt.grid(True)

plt.subplot(3,1,3)
plt.plot(t, filtered, label="After RC Filter", color="green")
plt.legend(); plt.grid(True)

plt.tight_layout()
plt.show()
