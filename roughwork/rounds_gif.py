"""Draw the working variables a to h for the 64 rounds (Problem 5)."""
from graphics import add_box, new_figure, save_gif

fig, ax = new_figure(8, 2)

for i in range(7):
    ax.annotate("", xy=(i + 1.35, 1.05), xytext=(i + 0.55, 1.05),
                arrowprops={"arrowstyle": "->"})

ax.text(0.45, 1.3, "T1 + T2", ha="center")
ax.text(4.45, 1.3, "d + T1", ha="center")

texts = []
for i, name in enumerate("abcdefgh"):
    colour = "orange" if name in "ae" else "white"
    add_box(ax, i, colour)
    ax.text(i + 0.45, -0.3, name, ha="center", va="center")
    texts.append(ax.text(i + 0.45, 0.5, "", ha="center", va="center"))

ax.set_xlim(-0.1, 8)
ax.set_ylim(-0.5, 1.6)

states = [[f"{name}0" for name in "abcdefgh"]]
for t in range(1, 9):
    old = states[-1]
    states.append([f"a{t}"] + old[:3] + [f"e{t}"] + old[4:7])


def draw(t):
    """Show the values held after t rounds."""
    ax.set_title(f"Rounds done: {t}")
    for text, value in zip(texts, states[t]):
        text.set_text(value)


save_gif(fig, draw, len(states), "rounds.gif")