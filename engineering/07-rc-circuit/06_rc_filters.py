"""
RC Filters: Low-Pass and High-Pass (Bode Plot + Real Signal)
Author: Elizabeth G. Taye

Physics idea
------------
A resistor and capacitor can act as a filter:

  Low-pass  (output across C):  H(f) = 1 / (1 + j*2*pi*f*R*C)
  High-pass (output across R):  H(f) = j*2*pi*f*R*C / (1 + j*2*pi*f*R*C)

The cutoff frequency is fc = 1 / (2*pi*R*C). In part 2, a noisy signal
is passed through the low-pass filter (solved in time with Euler's method)
to show how it removes high-frequency noise, like cleaning a sensor reading.
"""

import numpy as np
import matplotlib.pyplot as plt

R = 1000.0     # ohms
C = 1e-6       # farads
fc = 1 / (2 * np.pi * R * C)

# ---- Part 1: frequency response (Bode plot) ----
f = np.logspace(0, 5, 1000)
s = 1j * 2 * np.pi * f * R * C
H_low = 1 / (1 + s)
H_high = s / (1 + s)

# ---- Part 2: filtering a noisy signal in time ----
dt = 1e-5
t = np.arange(0, 0.05, dt)
rng = np.random.default_rng(seed=1)
clean = np.sin(2 * np.pi * 50 * t)                        # 50 Hz signal
noisy = clean + 0.4 * np.sin(2 * np.pi * 5000 * t) + 0.2 * rng.standard_normal(len(t))

v_out = np.zeros_like(t)
for k in range(1, len(t)):
    # Low-pass RC: dVout/dt = (Vin - Vout) / (R*C)
    v_out[k] = v_out[k - 1] + (noisy[k - 1] - v_out[k - 1]) / (R * C) * dt

print(f"Cutoff frequency fc = {fc:.1f} Hz")
print(f"At fc, the output is {20 * np.log10(1 / np.sqrt(2)):.2f} dB (about 70.7% of the input)")

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
ax[0].semilogx(f, 20 * np.log10(np.abs(H_low)), label="Low-pass", linewidth=2)
ax[0].semilogx(f, 20 * np.log10(np.abs(H_high)), label="High-pass", linewidth=2)
ax[0].axvline(fc, color="gray", linestyle="--", label=f"fc = {fc:.0f} Hz")
ax[0].axhline(-3, color="red", linestyle=":", label="-3 dB")
ax[0].set_title("Bode Plot of RC Filters")
ax[0].set_xlabel("Frequency (Hz)")
ax[0].set_ylabel("Gain (dB)")
ax[0].set_ylim(-60, 5)
ax[0].legend()
ax[0].grid(alpha=0.3, which="both")

ax[1].plot(t * 1000, noisy, color="lightgray", label="Noisy input")
ax[1].plot(t * 1000, v_out, color="tab:blue", linewidth=2, label="Low-pass output")
ax[1].plot(t * 1000, clean, "--", color="black", linewidth=1, label="Original 50 Hz signal")
ax[1].set_title("Removing Noise with a Low-Pass Filter")
ax[1].set_xlabel("Time (ms)")
ax[1].set_ylabel("Voltage (V)")
ax[1].legend(loc="upper right")
ax[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("06_rc_filters.png", dpi=150)
plt.show()
