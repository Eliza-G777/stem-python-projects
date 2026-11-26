"""
RL Circuit: How an Inductor Resists Changes in Current
Author: Elizabeth G. Taye

Physics idea
------------
Kirchhoff's Voltage Law for a battery (V), resistor (R) and inductor (L):

    V - I*R - L * dI/dt = 0   ->   dI/dt = (V - I*R) / L

An inductor "fights" sudden changes in current. When the switch closes,
the current rises slowly. When the switch opens (through a resistor),
the current decays slowly. The time constant is tau = L / R.
"""

import numpy as np
import matplotlib.pyplot as plt

V0 = 12.0      # battery voltage (V)
R = 6.0        # resistance (ohms)
L = 3.0        # inductance (henries)
tau = L / R    # time constant (s)

dt = 0.0005
t = np.arange(0, 5, dt)
switch_off_time = 2.5

I = np.zeros_like(t)
for i in range(1, len(t)):
    V = V0 if t[i - 1] < switch_off_time else 0.0
    dIdt = (V - I[i - 1] * R) / L
    I[i] = I[i - 1] + dIdt * dt

V_inductor = np.zeros_like(t)
for i in range(len(t)):
    V = V0 if t[i] < switch_off_time else 0.0
    V_inductor[i] = V - I[i] * R

print(f"Time constant tau = L/R = {tau:.2f} s")
print(f"Maximum current (V/R) = {V0 / R:.2f} A, simulated peak = {I.max():.3f} A")

fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ax[0].plot(t, I, linewidth=2)
ax[0].axhline(V0 / R, color="red", linestyle=":", label="Final current V/R")
ax[0].axvline(switch_off_time, color="gray", linestyle="--", label="Switch opened")
ax[0].set_ylabel("Current (A)")
ax[0].set_title("RL Circuit: Current Rises and Falls Slowly")
ax[0].legend()
ax[0].grid(alpha=0.3)

ax[1].plot(t, V_inductor, color="purple", linewidth=2)
ax[1].axvline(switch_off_time, color="gray", linestyle="--")
ax[1].set_ylabel("Inductor voltage (V)")
ax[1].set_xlabel("Time (s)")
ax[1].set_title("Inductor Voltage: a Spike When the Current Changes")
ax[1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("02_rl_circuit.png", dpi=150)
plt.show()
