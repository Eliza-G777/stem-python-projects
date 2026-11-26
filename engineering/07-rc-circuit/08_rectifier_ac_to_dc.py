"""
Rectifier: Turning AC from the Wall into DC for Electronics
Author: Elizabeth G. Taye

Physics idea
------------
Power grids deliver AC (in Ethiopia, 220 V at 50 Hz). Phones and computers
need DC. A rectifier uses diodes, which let current flow in only one
direction:

  - Half-wave rectifier: keeps only the positive half of the wave
  - Full-wave (bridge) rectifier: flips the negative half to positive
  - Smoothing capacitor: charges at each peak and slowly discharges into
    the load between peaks, making the output almost flat. The small
    leftover wobble is called "ripple".

The diode is modeled simply: it conducts when forward voltage > 0.7 V.
"""

import numpy as np
import matplotlib.pyplot as plt

V_peak = 12.0      # peak AC voltage after a step-down transformer (V)
f = 50.0           # grid frequency (Hz)
V_diode = 0.7      # diode forward voltage drop (V)
R_load = 500.0     # load resistance (ohms)
C = 470e-6         # smoothing capacitor (F)

dt = 1e-5
t = np.arange(0, 0.08, dt)
v_ac = V_peak * np.sin(2 * np.pi * f * t)

half_wave = np.maximum(v_ac - V_diode, 0)
full_wave = np.maximum(np.abs(v_ac) - 2 * V_diode, 0)   # bridge = 2 diodes on

# Full-wave with smoothing capacitor
v_smooth = np.zeros_like(t)
for k in range(1, len(t)):
    v_prev = v_smooth[k - 1]
    if full_wave[k] > v_prev:
        v_smooth[k] = full_wave[k]                       # diodes charge the capacitor
    else:
        v_smooth[k] = v_prev - v_prev / (R_load * C) * dt  # capacitor feeds the load

steady = v_smooth[t > 0.04]
ripple = steady.max() - steady.min()
print(f"DC output average: {steady.mean():.2f} V")
print(f"Ripple (peak-to-peak): {ripple:.2f} V")
print(f"Theory estimate: ripple ≈ V / (2 f R C) = {steady.max() / (2 * f * R_load * C):.2f} V")

plt.figure(figsize=(11, 6))
plt.plot(t * 1000, v_ac, color="lightgray", label="AC input")
plt.plot(t * 1000, half_wave, label="Half-wave rectified", alpha=0.8)
plt.plot(t * 1000, full_wave, label="Full-wave rectified", alpha=0.8)
plt.plot(t * 1000, v_smooth, color="black", linewidth=2.2, label="Full-wave + smoothing capacitor")
plt.axhline(0, color="black", linewidth=0.8)
plt.title("From AC to DC: Rectifier and Smoothing Capacitor")
plt.xlabel("Time (ms)")
plt.ylabel("Voltage (V)")
plt.legend(loc="lower right")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("08_rectifier_ac_to_dc.png", dpi=150)
plt.show()
