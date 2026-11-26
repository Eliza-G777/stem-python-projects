"""
Solar Panel I-V Curve and Maximum Power Point Tracking (MPPT)
Author: Elizabeth G. Taye

Physics idea
------------
A solar cell is modeled with the single-diode equation:

    I = I_ph - I_0 * (exp(V / (n * V_t)) - 1)

I_ph is the current made by sunlight (it grows with irradiance), I_0 is
the diode's saturation current and V_t is the thermal voltage. A panel
has many cells in series. Power is P = V * I, and there is one voltage
where the panel gives the most power: the Maximum Power Point.

Real solar chargers use an algorithm called "Perturb and Observe" to find
it: change the voltage a little, and if the power goes up keep going that
way; if it goes down, turn around. This is like the gradient search idea
in optimization. Off-grid solar can bring reliable power where the grid
often fails.
"""

import numpy as np
import matplotlib.pyplot as plt

cells = 36                 # cells in series
V_t = 0.0257               # thermal voltage at 25 °C (V)
n = 1.3                    # diode ideality factor
I_0 = 1e-7                 # saturation current (A)
I_sc_full_sun = 8.0        # short-circuit current at 1000 W/m^2 (A)


def panel_current(V, irradiance):
    I_ph = I_sc_full_sun * irradiance / 1000
    v_cell = V / cells
    return np.maximum(I_ph - I_0 * (np.exp(v_cell / (n * V_t)) - 1), 0)


V = np.linspace(0, 23, 2000)

fig, ax = plt.subplots(1, 2, figsize=(12, 4.8))
for G in (1000, 700, 400, 200):
    I = panel_current(V, G)
    P = V * I
    mpp = np.argmax(P)
    ax[0].plot(V, I, label=f"{G} W/m²", linewidth=2)
    ax[1].plot(V, P, label=f"{G} W/m²", linewidth=2)
    ax[1].plot(V[mpp], P[mpp], "ko")
    print(f"{G:4d} W/m²: max power {P[mpp]:6.1f} W at {V[mpp]:5.2f} V")

# Perturb and Observe MPPT at full sun
v_op, step, p_last = 8.0, 0.3, 0.0
path_v, path_p = [], []
for _ in range(40):
    p = v_op * panel_current(v_op, 1000)
    path_v.append(v_op)
    path_p.append(p)
    if p < p_last:
        step = -step            # power went down: turn around
    p_last = p
    v_op += step
ax[1].plot(path_v, path_p, "r.-", alpha=0.7, label="MPPT search path")
print(f"MPPT algorithm settled near {np.mean(path_v[-6:]):.2f} V, {np.mean(path_p[-6:]):.1f} W")

ax[0].set_title("Solar Panel I-V Curves")
ax[0].set_xlabel("Voltage (V)")
ax[0].set_ylabel("Current (A)")
ax[1].set_title("Power Curves and Maximum Power Points")
ax[1].set_xlabel("Voltage (V)")
ax[1].set_ylabel("Power (W)")
for a in ax:
    a.legend()
    a.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("10_solar_panel_mppt.png", dpi=150)
plt.show()
