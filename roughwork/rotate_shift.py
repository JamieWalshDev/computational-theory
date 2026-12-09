"""Compare rotating and shifting a word right (Problem 2)."""
from graphics import add_box, new_figure, save_png

x = 0x6A09E667  # the first word of H0, also a Sigma0 test input
n = 7  # sigma0 rotates by 7

bits = format(x, "032b")
rotr = bits[-n:] + bits[:-n]  # the last n bits wrap round to the front
shr = "0" * n + bits[:-n]  # the last n bits are lost, zeros fill in

# (label, bits, colour of each position)
rows = [
    (f"x = {x:08x}", bits, ["white"] * (32 - n) + ["orange"] * n),
    (f"ROTR(x, {n}) = {int(rotr, 2):08x}", rotr,
     ["orange"] * n + ["white"] * (32 - n)),
    (f"SHR(x, {n}) = {int(shr, 2):08x}", shr,
     ["lightgrey"] * n + ["white"] * (32 - n)),
]

fig, ax = new_figure(14, 4)

for row, (label, row_bits, colours) in enumerate(rows):
    y = -row * 1.6
    for i, (bit, colour) in enumerate(zip(row_bits, colours)):
        add_box(ax, i, colour, y=y)
        ax.text(i + 0.45, y + 0.5, bit, ha="center", va="center",
                family="monospace")
    ax.text(-0.5, y + 0.5, label, ha="right", va="center",
            family="monospace")

ax.set_title(f"Orange: the last {n} bits of x. ROTR moves them to the front;"
             f" SHR drops them and fills in zeros (grey).")
ax.set_xlim(-11, 32)
ax.set_ylim(-2 * 1.6 - 0.2, 1.2)
save_png(fig, "rotate_shift.png")
