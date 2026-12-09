"""Show how messages near a block boundary are padded (Problem 4)."""
from graphics import new_figure, save_png

BLOCK = 64  # bytes in a 512-bit block

# (row label, message length in bytes), as in the Problem 4 and 6 tests
messages = [
    ("abc", 3),
    ("55 bytes", 55),
    ("56 bytes", 56),
    ("64 bytes", 64),
]

# (part, colour), in the order pad() joins them
parts = [
    ("message", "lightblue"),
    ("0x80 (the 1 bit)", "red"),
    ("zero bytes", "white"),
    ("64-bit length", "orange"),
]

fig, ax = new_figure(12, 4)

for row, (label, length) in enumerate(messages):
    zero_bytes = (BLOCK - 9 - length) % BLOCK  # 9 = 0x80 + 8 length bytes
    widths = [length, 1, zero_bytes, 8]
    y = -row
    left = 0
    for (part, colour), width in zip(parts, widths):
        ax.barh(y, width, left=left, height=0.6, color=colour,
                edgecolor="black", label=part if row == 0 else None)
        left += width
    blocks = left // BLOCK
    ax.text(-2, y, label, ha="right", va="center")
    ax.text(left + 2, y, f"{blocks} block{'s' if blocks > 1 else ''}",
            va="center")

for x in (BLOCK, 2 * BLOCK):
    ax.vlines(x, -len(messages) + 0.6, 0.45, color="black",
              linestyle="--")
    ax.text(x, 0.6, f"{x} bytes", ha="center", backgroundcolor="white")

ax.set_xlim(-12, 2 * BLOCK + 14)
ax.set_ylim(-len(messages) - 0.4, 1)
ax.legend(loc="lower center", ncol=4, frameon=False)
save_png(fig, "padding.png")
