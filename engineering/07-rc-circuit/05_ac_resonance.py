"""
AC Circuits and Resonance with Complex Numbers (Phasors)
Author: Elizabeth G. Taye

Physics idea
------------
In AC circuits, resistors, inductors and capacitors each have an
impedance Z, written as a complex number:

    Z_R = R,   Z_L = j * omega * L,   Z_C = 1 / (j * omega * C)

For a series RLC circuit, Z = Z_R + Z_L + Z_C and the current is I = V / Z.
At the resonant frequency f0 = 1 / (2*pi*sqrt(L*C)), the inductor and
capacitor cancel each other, so the current is largest. This is how a
radio tunes to one station.
"""

import numpy as np
import matplotlib.pyplot as plt

V_amp = 10.0   # source amplitude (V)
L = 0.01       # H
C = 1e-6       # F
f0 = 1 / (2 * np.pi * np.sqrt(L * C))

f = np.linspace(100, 5000, 3000)
omega = 2 * np.pi * f

plt.figure(figsize=(11, 4.5))
plt.subplot(1, 2, 1)
for R in (10, 30, 100):
    Z = R + 1j * omega * L + 1 / (1j * omega * C)
    I = V_amp / Z
    Q = (1 / R) * np.sqrt(L / C)
    plt.plot(f, np.abs(I) * 1000, label=f"R = {R} Ω (Q = {Q:.1f})", linewidth=2)
plt.axvline(f0, color="gray", linestyle="--", label=f"f0 = {f0:.0f} Hz")
plt.title("Current vs Frequency (Resonance)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Current amplitude (mA)")
plt.legend()
plt.grid(alpha=0.3)

plt.subplot(1, 2, 2)
R = 30
Z = R + 1j * omega * L + 1 / (1j * omega * C)
plt.plot(f, np.degrees(np.angle(V_amp / Z)), color="purple", linewidth=2)
plt.axvline(f0, color="gray", linestyle="--")
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Phase of Current (R = 30 Ω)")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Phase (degrees)")
plt.grid(alpha=0.3)

print(f"Resonant frequency f0 = {f0:.1f} Hz")
print("Below f0 the circuit acts like a capacitor (current leads voltage);")
print("above f0 it acts like an inductor (current lags voltage).")

plt.tight_layout()
plt.savefig("05_ac_resonance.png", dpi=150)
plt.show()
