#!/usr/bin/env -S uv run --with matplotlib --script
"""Schematic of the setup, from rules the model is asked to follow to
rules that are enforced.

Usage:
    ./scripts/how-setup.py

Writes figures/how-setup.png.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

out = Path(__file__).resolve().parent.parent / "figures" / "how-setup.png"

teal, slate, brick = "#1f6f8b", "#4a5899", "#b5432f"
ink, muted = "#333333", "#6b7280"
plt.rcParams.update({"font.size": 15, "font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(10, 6.2), dpi=200)
fig.subplots_adjust(0, 0, 1, 1)
ax.set_xlim(0, 100)
ax.set_ylim(0, 62)
ax.set_aspect("equal")
ax.axis("off")


def box(x0, y0, x1, y1, edge, fill="white", lw=2.2):
    ax.add_patch(FancyBboxPatch(
        (x0, y0), x1 - x0, y1 - y0,
        boxstyle="round,pad=0,rounding_size=1.6",
        facecolor=fill, edgecolor=edge, linewidth=lw,
    ))


def text(x, y, s, color=ink, **kw):
    ax.text(x, y, s, color=color, ha="center", va="center",
            linespacing=1.3, **kw)


# Four layers, each a column: what it is, when it applies, an example.
layers = [
    ("CLAUDE.md", "every session", "house rules,\nwriting style,\ngit",
     teal, "#e8f1f5"),
    ("Skills", "when the task\nmatches", "minutes,\nPR text,\nliterature",
     teal, "#e8f1f5"),
    ("Hooks", "every tool call", "no PR until\nchecks pass,\nload guard",
     slate, "#eef0f7"),
    ("Review bot", "every pull\nrequest", "a second\nmodel reads\nthe diff",
     brick, "#f7ecea"),
]
w, gap, x = 22.5, 2, 1.5
for name, when, eg, edge, fill in layers:
    box(x, 19, x + w, 56, edge, fill)
    text(x + w / 2, 51.5, name, edge, fontsize=18, fontweight="bold")
    text(x + w / 2, 43.5, when, muted, fontsize=14)
    ax.plot([x + 3, x + w - 3], [38.5, 38.5], color=edge, lw=1.2)
    text(x + w / 2, 29, eg, ink, fontsize=14)
    x += w + gap

# The spectrum underneath, from asked to enforced.
ax.add_patch(FancyArrowPatch(
    (2, 8), (98, 8), arrowstyle="-|>", mutation_scale=26, color=ink,
    linewidth=2.4,
))
ax.text(2, 3, "Asked of the model", color=teal, fontsize=15,
        fontweight="bold", va="center")
ax.text(98, 3, "Run by code, every time", color=brick, fontsize=15,
        fontweight="bold", va="center", ha="right")

fig.savefig(out, facecolor="white")
