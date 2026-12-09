"""Show how adding 2**52 puts K[0] in a float's low bits (Problem 3)."""
import numpy as np

from graphics import add_box, new_figure, save_png

# the same steps as fraction_to_u32, for the cube root of 2
root = np.cbrt(2)
frac = root - np.floor(root)
scaled = np.floor(frac * 2**32)
bits = np.array(scaled + 2**52).astype('>f8').tobytes().hex()

# (first hex digit, last hex digit + 1, colour, label)
groups = [
    (0, 3, "lightgrey", "sign + exponent\n(set by adding 2**52)"),
    (3, 8, "white", "always zero"),
    (8, 16, "orange", f"first 32 fraction bits = K[0] = {bits[8:]}"),
]

fig, ax = new_figure(12, 4)

steps = [
    f"1. cube root of 2 = {root:.6f}, fractional part = {frac:.6f}",
    f"2. x 2**32, then floor = {scaled:.0f}",
    f"3. + 2**52, read the float's 64 bits as hex = {bits}",
]
for row, step in enumerate(steps):
    ax.text(0, 3.4 - row * 0.5, step, va="center", family="monospace")

for start, end, colour, label in groups:
    for i in range(start, end):
        add_box(ax, i, colour)
        ax.text(i + 0.45, 0.5, bits[i], ha="center", va="center",
                family="monospace", fontsize=14)
    ax.plot([start, end - 0.1], [-0.15, -0.15], color="black")
    ax.text((start + end - 0.1) / 2, -0.35, label, ha="center", va="top")

ax.set_xlim(-0.1, 16)
ax.set_ylim(-1.3, 3.7)
save_png(fig, "float_bits.png")
