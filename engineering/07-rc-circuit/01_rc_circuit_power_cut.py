"""
RC Circuit Simulation: Charging, Power Cut, and Recharging
Author: Elizabeth G. Taye

Physics idea
------------
Kirchhoff's Voltage Law (KVL): around a closed loop, the voltages add up to zero.

For a battery (V), a resistor (R) and a capacitor (C) in series:

    V(t) - I*R - q/C = 0

Since current is the rate of change of charge, I = dq/dt, so:

    dq/dt = (V(t) - q/C) / R

This is a first-order differential equation. Here it is solved step by step
with Euler's method and then checked against the exact solution.

The "power cut" is modeled by setting the battery voltage to 0 for a while,
so the capacitor discharges through the resistor. When the power returns,
it charges again.
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------- Circuit values ----------------
V0 = 5.0        # battery voltage (volts)
R = 1000.0      # resistance (ohms)
C = 0.001       # capacitance (farads), 1 mF
tau = R * C     # time constant (seconds) = 1 s

# ---------------- Time settings ----------------
dt = 0.001                 # time step (s)
t_end = 10.0               # total simulation time (s)
t = np.arange(0, t_end, dt)

# Power is cut between these times (seconds)
cut_start, cut_end = 4.0, 6.0


def battery_voltage(time):
    """Battery gives V0, except during the power cut."""
    if cut_start <= time < cut_end:
        return 0.0
    return V0


# ---------------- Euler's method ----------------
q = np.zeros_like(t)       # charge on capacitor (coulombs), starts empty
for i in range(1, len(t)):
    dqdt = (battery_voltage(t[i - 1]) - q[i - 1] / C) / R
    q[i] = q[i - 1] + dqdt * dt

v_cap = q / C              # capacitor voltage = q / C


# ---------------- Exact solution (to check) ----------------
def exact_voltage(time):
    """Piecewise exact solution: charge, discharge, recharge."""
    if time < cut_start:
        return V0 * (1 - np.exp(-time / tau))
    v_at_cut = V0 * (1 - np.exp(-cut_start / tau))
    if time < cut_end:
        return v_at_cut * np.exp(-(time - cut_start) / tau)
    v_at_return = v_at_cut * np.exp(-(cut_end - cut_start) / tau)
    return V0 - (V0 - v_at_return) * np.exp(-(time - cut_end) / tau)


v_exact = np.array([exact_voltage(x) for x in t])
max_error = np.max(np.abs(v_cap - v_exact))

# ---------------- Results ----------------
print(f"Time constant (tau = RC): {tau:.2f} s")
print(f"Capacitor voltage just before power cut: {v_cap[int(cut_start / dt) - 1]:.3f} V")
print(f"Capacitor voltage just before power returns: {v_cap[int(cut_end / dt) - 1]:.3f} V")
print(f"Final capacitor voltage: {v_cap[-1]:.3f} V")
print(f"Largest difference between Euler and exact solution: {max_error:.5f} V")

# ---------------- Plot ----------------
plt.figure(figsize=(10, 5))
plt.plot(t, v_cap, label="Euler simulation", linewidth=2)
plt.plot(t, v_exact, "--", label="Exact solution", linewidth=1.5)
plt.axvspan(cut_start, cut_end, color="gray", alpha=0.2, label="Power cut")
plt.axhline(V0, color="red", linestyle=":", label=f"Battery voltage ({V0} V)")
plt.title("RC Circuit: Charging, Power Cut, and Recharging (Kirchhoff's Voltage Law)")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor voltage (V)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("01_rc_circuit_power_cut.png", dpi=150)
plt.show()
