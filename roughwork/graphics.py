"""Shared drawing and saving code for the graphics scripts.

AI use: this file, and the snippets used in the scripts that import it,
were supplied by Claude (Opus 5.5, via Claude Code) at my request.
Scripts: rounds_gif.py, schedule.py, float_bits.py, padding.py,
rotate_shift.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

IMG = Path(__file__).parent.parent / "img"


def new_figure(width, height):
    """Return a blank figure and its axes, with the axis lines hidden."""
    fig, ax = plt.subplots(figsize=(width, height))
    ax.axis("off")
    return fig, ax


def add_box(ax, x, colour="white", y=0):
    """Draw one box with its bottom-left corner at (x, y), returning it."""
    box = plt.Rectangle((x, y), 0.9, 1, facecolor=colour, edgecolor="black")
    ax.add_patch(box)
    return box


def save_png(fig, name):
    """Save a still picture into img/."""
    fig.savefig(IMG / name, dpi=200)


def save_gif(fig, draw, frames, name, interval=1000):
    """Save an animation into img/, calling draw once per frame.

    interval is how long each frame shows, in milliseconds.
    """
    animation = FuncAnimation(fig, draw, frames=frames, interval=interval)
    animation.save(IMG / name, writer="pillow", dpi=150)