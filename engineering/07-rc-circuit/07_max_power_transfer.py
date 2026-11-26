"""
Maximum Power Transfer Theorem
Author: Elizabeth G. Taye

Physics idea
------------
Every real battery or generator has an internal resistance r. When it
powers a load resistor R_L:

    I = V / (r + R_L)
    P_load = I^2 * R_L
    Efficiency = R_L / (r + R_L)

The load receives the MOST power when R_L = r, but then only 50% of the
energy reaches the load. Power engineers usually choose high efficiency
instead, while radio and audio engineers often choose maximum power.
"""

import numpy as np
import matplotlib.pyplot as plt

V = 12.0       # source voltage (V)
r = 4.0        # internal resistance (ohms)

R_L = np.linspace(0.1, 30, 1000)
I = V / (r + R_L)
P_load = I ** 2 * R_L
efficiency = R_L / (r + R_L) * 100

best = np.argmax(P_load)
print(f"Maximum power {P_load[best]:.2f} W at R_L = {R_L[best]:.2f} Ω (internal r = {r} Ω)")
print(f"Theory: P_max = V^2 / (4r) = {V ** 2 / (4 * r):.2f} W, efficiency at that point = 50%")

fig, ax1 = plt.subplots(figsize=(10, 5))
ax1.plot(R_L, P_load, color="tab:blue", linewidth=2, label="Power to load")
ax1.axvline(r, color="gray", linestyle="--", label=f"R_L = r = {r} Ω")
ax1.set_xlabel("Load resistance R_L (Ω)")
ax1.set_ylabel("Power delivered (W)", color="tab:blue")
ax1.grid(alpha=0.3)

ax2 = ax1.twinx()
ax2.plot(R_L, efficiency, color="tab:green", linewidth=2, label="Efficiency")
ax2.set_ylabel("Efficiency (%)", color="tab:green")

lines = ax1.get_legend_handles_labels()[0] + ax2.get_legend_handles_labels()[0]
labels = ax1.get_legend_handles_labels()[1] + ax2.get_legend_handles_labels()[1]
ax1.legend(lines, labels, loc="center right")
plt.title("Maximum Power Transfer vs Efficiency")
plt.tight_layout()
plt.savefig("07_max_power_transfer.png", dpi=150)
plt.show()
