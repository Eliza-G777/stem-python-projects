# Electrical & Computer Engineering Simulations in Python

**Author:** Elizabeth G. Taye

A collection of simulations I built to see the physics and mathematics of electrical engineering in action: circuits, AC power, filters, electric fields, solar energy and digital logic. Each program turns an equation from physics class into code, solves it, and plots the result.

Many of these connect to everyday life in Ethiopia, where power cuts are common: how a capacitor loses and regains charge, how AC from the grid becomes DC for a phone, and how solar panels can provide reliable power.

## Projects

| # | Project | Key idea |
|---|---------|----------|
| 01 | [RC circuit with power cut](01_rc_circuit_power_cut.py) | Kirchhoff's voltage law → differential equation, solved with Euler's method and checked against the exact solution |
| 02 | [RL circuit](02_rl_circuit.py) | Inductors resist changes in current; time constant τ = L/R |
| 03 | [RLC damped oscillation](03_rlc_damped_oscillation.py) | Second-order ODE: underdamped, critically damped and overdamped circuits |
| 04 | [Kirchhoff circuit solver](04_kirchhoff_circuit_solver.py) | Nodal analysis with Kirchhoff's current law, solved as a matrix equation with linear algebra |
| 05 | [AC resonance](05_ac_resonance.py) | Complex impedance (phasors) and resonance, the principle behind radio tuning |
| 06 | [RC filters](06_rc_filters.py) | Low-pass and high-pass filters, Bode plot, and removing noise from a real signal |
| 07 | [Maximum power transfer](07_max_power_transfer.py) | The trade-off between maximum power and efficiency |
| 08 | [Rectifier: AC to DC](08_rectifier_ac_to_dc.py) | Half-wave and full-wave rectifiers with a smoothing capacitor and ripple |
| 09 | [Electric field of point charges](09_electric_field_charges.py) | Coulomb's law, superposition, field lines and equipotentials |
| 10 | [Solar panel and MPPT](10_solar_panel_mppt.py) | Solar cell diode model and the Perturb-and-Observe algorithm that finds maximum power |
| 11 | [4-bit adder from logic gates](11_digital_logic_adder.py) | Building NOT, AND, OR, XOR, and a full adder only from NAND gates; tested on all 256 inputs |

## How to run

```bash
pip install numpy matplotlib
python 01_rc_circuit_power_cut.py
```

Each program prints its results and saves a graph as a `.png` file with the same number.

## Methods used

- Euler's method for differential equations (first and second order)
- Linear algebra (matrix solving) for circuit analysis
- Complex numbers for AC circuits
- Checking numerical results against exact formulas and physical laws
- Simple optimization (searching for a maximum)

## What I learned

Writing these programs showed me that the equations in my physics and math classes describe real systems I can build and test. Changing one value, such as a resistor, a capacitor or the length of a power cut, and watching the graph change helped me understand each idea far better than formulas alone.
