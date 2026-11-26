"""
Kirchhoff Circuit Solver: Finding Every Current in a Multi-Loop Circuit
Author: Elizabeth G. Taye

Physics idea
------------
Nodal analysis uses Kirchhoff's Current Law (KCL): at every node, the
current flowing in equals the current flowing out. Writing KCL at each
node gives a system of linear equations:

    G * V = I

G is the conductance matrix (1/R values), V holds the unknown node
voltages, and I holds the known current sources. Solving it with linear
algebra gives every voltage, and Ohm's law then gives every current.

Circuit used here (node 0 is ground):

    12 V source between node 1 and ground (through R1 = 2 Ω into node 2)
    R2 = 4 Ω  : node 2 -> ground
    R3 = 3 Ω  : node 2 -> node 3
    R4 = 6 Ω  : node 3 -> ground
    R5 = 5 Ω  : node 3 -> node 4
    R6 = 10 Ω : node 4 -> ground
    5 V source: drives node 4 through R7 = 1 Ω
"""

import numpy as np
import matplotlib.pyplot as plt

# Each resistor: (name, node_a, node_b, resistance). Node 0 = ground.
resistors = [
    ("R1", "S1", 2, 2.0),
    ("R2", 2, 0, 4.0),
    ("R3", 2, 3, 3.0),
    ("R4", 3, 0, 6.0),
    ("R5", 3, 4, 5.0),
    ("R6", 4, 0, 10.0),
    ("R7", "S2", 4, 1.0),
]
sources = {"S1": 12.0, "S2": 5.0}   # fixed source voltages (V)
unknown_nodes = [2, 3, 4]
index = {node: k for k, node in enumerate(unknown_nodes)}

n = len(unknown_nodes)
G = np.zeros((n, n))
I = np.zeros(n)


def voltage_known(node):
    if node == 0:
        return 0.0
    if node in sources:
        return sources[node]
    return None


# Build the KCL equations ("stamping" each resistor into the matrix)
for name, a, b, R in resistors:
    g = 1 / R
    for this, other in ((a, b), (b, a)):
        if this in index:
            G[index[this], index[this]] += g
            if other in index:
                G[index[this], index[other]] -= g
            else:
                I[index[this]] += g * voltage_known(other)

V = np.linalg.solve(G, I)
node_voltage = {0: 0.0, **sources, **{node: V[index[node]] for node in unknown_nodes}}

print("Node voltages:")
for node in unknown_nodes:
    print(f"  Node {node}: {node_voltage[node]:.3f} V")

print("\nResistor currents (from first node to second) and power:")
names, currents, powers = [], [], []
for name, a, b, R in resistors:
    current = (node_voltage[a] - node_voltage[b]) / R
    power = current ** 2 * R
    names.append(name)
    currents.append(current)
    powers.append(power)
    print(f"  {name}: I = {current:+.3f} A,  P = {power:.3f} W")

# Check KCL at every unknown node (should be ~0)
print("\nKCL check (sum of currents leaving each node):")
for node in unknown_nodes:
    total = 0.0
    for name, a, b, R in resistors:
        if a == node:
            total += (node_voltage[a] - node_voltage[b]) / R
        elif b == node:
            total += (node_voltage[b] - node_voltage[a]) / R
    print(f"  Node {node}: {total:.2e} A")

fig, ax = plt.subplots(1, 2, figsize=(11, 4.5))
ax[0].bar(names, currents, color="steelblue")
ax[0].axhline(0, color="black", linewidth=0.8)
ax[0].set_title("Current Through Each Resistor")
ax[0].set_ylabel("Current (A)")
ax[1].bar(names, powers, color="darkorange")
ax[1].set_title("Power Used by Each Resistor")
ax[1].set_ylabel("Power (W)")
for a in ax:
    a.grid(axis="y", alpha=0.3)
plt.suptitle("Kirchhoff's Laws Solved with Linear Algebra")
plt.tight_layout()
plt.savefig("04_kirchhoff_circuit_solver.png", dpi=150)
plt.show()
