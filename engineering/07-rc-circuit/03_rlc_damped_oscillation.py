"""
Series RLC Circuit: Underdamped, Critically Damped and Overdamped
Author: Elizabeth G. Taye

Physics idea
------------
Kirchhoff's Voltage Law for a charged capacitor discharging through
a resistor and an inductor:

    L * d2q/dt2 + R * dq/dt + q / C = 0

This is a second-order differential equation, the same form as a mass on a
spring with friction. Depending on R, the charge either oscillates
(underdamped), returns to zero as fast as possible (critically damped),
or returns slowly without oscillating (overdamped).

Critical resistance: R_c = 2 * sqrt(L / C)
"""

import numpy as np
import matplotlib.pyplot as plt

L = 0.5        # inductance (H)
C = 0.002      # capacitance (F)
q0 = 0.01      # starting charge on capacitor (C)

R_critical = 2 * np.sqrt(L / C)
cases = {
    f"Underdamped (R = {0.2 * R_critical:.1f} Ω)": 0.2 * R_critical,
    f"Critically damped (R = {R_critical:.1f} Ω)": R_critical,
    f"Overdamped (R = {3 * R_critical:.1f} Ω)": 3 * R_critical,
}

dt = 0.0001
t = np.arange(0, 1.0, dt)


def simulate(R):
    """Solve the RLC equation with the semi-implicit Euler method."""
    q = np.zeros_like(t)
    i_curr = np.zeros_like(t)   # current = dq/dt
    q[0] = q0
    for k in range(1, len(t)):
        di = (-R * i_curr[k - 1] - q[k - 1] / C) / L
        i_curr[k] = i_curr[k - 1] + di * dt
        q[k] = q[k - 1] + i_curr[k] * dt
    return q


natural_freq = 1 / (2 * np.pi * np.sqrt(L * C))
print(f"Critical resistance = {R_critical:.2f} ohms")
print(f"Natural frequency (no resistance) = {natural_freq:.2f} Hz")

plt.figure(figsize=(10, 5))
for label, R in cases.items():
    plt.plot(t, simulate(R) / C, label=label, linewidth=2)
plt.axhline(0, color="black", linewidth=0.8)
plt.title("Series RLC Circuit: Three Kinds of Damping")
plt.xlabel("Time (s)")
plt.ylabel("Capacitor voltage (V)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("03_rlc_damped_oscillation.png", dpi=150)
plt.show()
