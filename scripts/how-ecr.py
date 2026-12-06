#!/usr/bin/env -S uv run --with matplotlib --script
"""Schematic of an early career researcher's role, before and with agents.

Usage:
    ./scripts/how-ecr.py

Writes figures/how-ecr.png.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

out = Path(__file__).resolve().parent.parent / "figures" / "how-ecr.png"

teal, slate, brick = "#1f6f8b", "#4a5899", "#b5432f"
ink, muted, grey = "#333333", "#6b7280", "#f3f4f6"
plt.rcParams.update({"font.size": 15, "font.family": "DejaVu Sans"})
fig, ax = plt.subplots(figsize=(10, 6.6), dpi=200)
fig.subplots_adjust(0, 0, 1, 1)
ax.set_xlim(0, 100)
ax.set_ylim(0, 66)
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


def arrow(a, b, color=ink):
    ax.add_patch(FancyArrowPatch(
        a, b, arrowstyle="-|>", mutation_scale=22, color=color,
        linewidth=2.2, shrinkA=0, shrinkB=0,
    ))


def column(x0, title, title_color, rows):
    """Three stacked boxes joined by arrows, top to bottom."""
    w = 44
    text(x0 + w / 2, 62, title, title_color, fontsize=19,
         fontweight="bold")
    tops = [56, 38, 20]
    for (who, what, edge, fill), top in zip(rows, tops):
        box(x0, top - 14, x0 + w, top, edge, fill)
        text(x0 + w / 2, top - 4, who, edge, fontsize=16,
             fontweight="bold")
        text(x0 + w / 2, top - 9.5, what, ink, fontsize=13.5)
    for top in tops[:-1]:
        arrow((x0 + w / 2, top - 14), (x0 + w / 2, top - 18 + 0.2))


column(3, "Before", muted, [
    ("Senior researcher", "question and model", slate, "#eef0f7"),
    ("PhD student", "implements parts", teal, "#e8f1f5"),
    ("Senior researcher", "reviews", slate, "#eef0f7"),
])
column(53, "Now", brick, [
    ("Senior researcher", "question, model, steers", slate, "#eef0f7"),
    ("Agents", "implement", muted, grey),
    ("PhD student", "reviews text, flags gaps,\nbrings ideas", teal,
     "#e8f1f5"),
])

fig.savefig(out, facecolor="white")
