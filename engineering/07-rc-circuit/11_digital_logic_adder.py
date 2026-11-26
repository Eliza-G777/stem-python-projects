"""
Digital Logic: Building a 4-Bit Adder from Logic Gates
Author: Elizabeth G. Taye

Computer engineering idea
-------------------------
Every computer adds numbers using tiny circuits made of logic gates.
Here, everything is built from only NAND gates, because any logic
circuit can be made from NAND alone:

    NOT, AND, OR, XOR  ->  Half adder  ->  Full adder  ->  4-bit adder

The program tests the adder on every possible pair of 4-bit numbers
(0 to 15) and shows a timing diagram of signals for one addition.
"""

import matplotlib.pyplot as plt

gate_count = 0


def NAND(a, b):
    global gate_count
    gate_count += 1
    return 0 if (a and b) else 1


def NOT(a):
    return NAND(a, a)


def AND(a, b):
    return NOT(NAND(a, b))


def OR(a, b):
    return NAND(NOT(a), NOT(b))


def XOR(a, b):
    n = NAND(a, b)
    return NAND(NAND(a, n), NAND(b, n))


def full_adder(a, b, carry_in):
    s1 = XOR(a, b)
    total = XOR(s1, carry_in)
    carry_out = OR(AND(a, b), AND(s1, carry_in))
    return total, carry_out


def add_4bit(x, y):
    """Add two numbers 0-15 bit by bit, like a real ripple-carry adder."""
    a_bits = [(x >> i) & 1 for i in range(4)]
    b_bits = [(y >> i) & 1 for i in range(4)]
    carry = 0
    sum_bits, carries = [], []
    for i in range(4):
        s, carry = full_adder(a_bits[i], b_bits[i], carry)
        sum_bits.append(s)
        carries.append(carry)
    result = sum(bit << i for i, bit in enumerate(sum_bits)) + (carry << 4)
    return result, a_bits, b_bits, sum_bits, carries


# Print the truth table of a full adder
print("Full adder truth table")
print(" A B Cin | Sum Cout")
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            s, co = full_adder(a, b, c)
            print(f" {a} {b}  {c}  |  {s}    {co}")

# Test every pair of 4-bit numbers
errors = 0
for x in range(16):
    for y in range(16):
        if add_4bit(x, y)[0] != x + y:
            errors += 1
print(f"\nTested all 256 additions: {errors} errors")

gate_count = 0
x, y = 11, 6
result, a_bits, b_bits, sum_bits, carries = add_4bit(x, y)
print(f"{x} + {y} = {result}   ({x:04b} + {y:04b} = {result:05b})")
print(f"NAND gates used for one 4-bit addition: {gate_count}")

# Signal diagram for 11 + 6
signals = {}
for i in range(4):
    signals[f"A{i}"] = a_bits[i]
    signals[f"B{i}"] = b_bits[i]
for i in range(4):
    signals[f"Sum{i}"] = sum_bits[i]
    signals[f"Carry{i}"] = carries[i]

fig, ax = plt.subplots(figsize=(9, 6))
names = list(signals)
for row, name in enumerate(reversed(names)):
    value = signals[name]
    color = "tab:green" if value else "lightgray"
    ax.barh(row, 1, color=color, edgecolor="black")
    ax.text(0.5, row, str(value), ha="center", va="center", fontsize=12, fontweight="bold")
ax.set_yticks(range(len(names)))
ax.set_yticklabels(list(reversed(names)))
ax.set_xticks([])
ax.set_title(f"4-Bit Adder Signals: {x} ({x:04b}) + {y} ({y:04b}) = {result} ({result:05b})")
plt.tight_layout()
plt.savefig("11_digital_logic_adder.png", dpi=150)
plt.show()
