"""
Electric Field and Potential of Point Charges
Author: Elizabeth G. Taye

Physics idea
------------
Coulomb's law: a point charge q creates an electric field

    E = k * q / r^2   (pointing away from positive charges)

and an electric potential V = k * q / r, where k = 8.99e9 N*m^2/C^2.
For several charges, the fields and potentials simply add up
(superposition). Field lines show the direction a positive test charge
would be pushed. Equipotential lines connect points with the same voltage.
"""

import numpy as np
import matplotlib.pyplot as plt

k = 8.99e9
# (charge in coulombs, x, y) -- a dipole plus one extra charge
charges = [(1e-9, -1.0, 0.0), (-1e-9, 1.0, 0.0), (0.5e-9, 0.0, 1.5)]

x = np.linspace(-3, 3, 300)
y = np.linspace(-3, 3, 300)
X, Y = np.meshgrid(x, y)
Ex = np.zeros_like(X)
Ey = np.zeros_like(Y)
V = np.zeros_like(X)

for q, cx, cy in charges:
    dx, dy = X - cx, Y - cy
    r = np.sqrt(dx ** 2 + dy ** 2)
    r = np.maximum(r, 0.05)            # avoid dividing by zero at the charge
    Ex += k * q * dx / r ** 3
    Ey += k * q * dy / r ** 3
    V += k * q / r

print("Electric potential at the origin:",
      f"{sum(k * q / np.hypot(cx, cy) for q, cx, cy in charges):.2f} V")

fig, ax = plt.subplots(figsize=(8, 7))
levels = np.linspace(-30, 30, 25)
contour = ax.contourf(X, Y, np.clip(V, -30, 30), levels=levels, cmap="RdBu_r", alpha=0.6)
ax.streamplot(X, Y, Ex, Ey, color="black", linewidth=0.7, density=1.4, arrowsize=0.8)
for q, cx, cy in charges:
    ax.scatter(cx, cy, s=250, color="red" if q > 0 else "blue", edgecolor="black", zorder=3)
    ax.text(cx, cy, "+" if q > 0 else "−", color="white", ha="center", va="center",
            fontsize=16, fontweight="bold", zorder=4)
fig.colorbar(contour, label="Electric potential (V)")
ax.set_title("Electric Field Lines and Potential of Three Point Charges")
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_aspect("equal")
plt.tight_layout()
plt.savefig("09_electric_field_charges.png", dpi=150)
plt.show()
