"""Animate how the message schedule is built, word by word (Problem 5)."""
from graphics import add_box, new_figure, save_gif

ROW = 16  # words per row, so the first row is the block itself

fig, ax = new_figure(12, 4)

boxes = []
for i in range(64):
    x, y = i % ROW, -(i // ROW) * 1.2
    boxes.append(add_box(ax, x, y=y))
    ax.text(x + 0.45, y + 0.5, f"W{i}", ha="center", va="center",
            fontsize=8)

ax.set_xlim(-0.1, ROW)
ax.set_ylim(-3 * 1.2 - 0.1, 1.1)


def draw(t):
    """Colour the boxes for building word t."""
    sources = [t - 16, t - 15, t - 7, t - 2]
    for i, box in enumerate(boxes):
        if i == t:
            box.set_facecolor("orange")  # the word being built
        elif i in sources:
            box.set_facecolor("lightblue")  # the words it is built from
        elif i < t:
            box.set_facecolor("white")  # already built
        else:
            box.set_facecolor("lightgrey")  # not built yet
    ax.set_title(f"W{t} = sigma1(W{t - 2}) + W{t - 7} + sigma0(W{t - 15})"
                 f" + W{t - 16}")


save_gif(fig, draw, range(16, 64), "schedule.gif", interval=500)
