"""Sam's steers on the fine-tuning work, by date and kind.

Run with: uv run --with matplotlib scripts/finetune-steers.py
Sources: seabbs/bdbv-hub-modelling issue and PR comments by seabbs
(#408, #1114, #1123, #1141, #1277, #1496), read 6 December 2026, and
the agents' notes of decisions taken in conversation (15 to 22 November).
"""

from datetime import date
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt

TEAL = "#1f6f8b"
SLATE = "#4a5899"
BRICK = "#b5432f"
GREY = "#6b6b6b"

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT = OUT / "finetune-steers.png"

# (kind, date, label)
STEERS = [
    ("Design", date(2026, 11, 15),
     "A fixed simulation grid I approve, no agent tuning it"),
    ("Design", date(2026, 11, 17),
     "Report the last checkpoint, never pick on real data"),
    ("Design", date(2026, 11, 19),
     "Validation simulations and a true held-out set"),
    ("Design", date(2026, 11, 22), "One workflow, no side scripts"),
    ("Said no", date(2026, 11, 25),
     "No grid changes to fix the Ebola results"),
    ("Said no", date(2026, 11, 25),
     "Drop the imputed weekly releases"),
    ("Compute", date(2026, 11, 25), "Score checkpoints on the GPU"),
    ("Design", date(2026, 11, 27),
     "Check Chronos-2's claim it learns how places relate"),
    ("Compute", date(2026, 12, 5),
     "Scoring is bursty, do not hold a GPU for it"),
]
COLOURS = {"Design": TEAL, "Compute": SLATE, "Said no": BRICK}

fig, ax = plt.subplots(figsize=(12, 6.2))
for i, (kind, day, label) in enumerate(STEERS):
    y = len(STEERS) - 1 - i
    ax.scatter(day, y, s=170, color=COLOURS[kind], zorder=3)
    # Late steers are labelled on the left so they stay in the frame.
    late = day >= date(2026, 11, 27)
    ax.text(day, y, f"{label}   " if late else f"   {label}",
            ha="right" if late else "left", va="center", fontsize=14,
            color="#222222")
for kind, colour in COLOURS.items():
    ax.scatter([], [], s=120, color=colour, label=kind)
ax.legend(loc="upper right", frameon=False, fontsize=14)

ax.set_ylim(-0.7, len(STEERS) - 0.3)
ax.set_xlim(date(2026, 11, 14), date(2026, 12, 13))
ax.xaxis.set_major_locator(
    mdates.DayLocator(bymonthday=[15, 20, 25, 30, 5])
)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%-d %b"))
ax.tick_params(axis="x", labelsize=14, colors=GREY)
ax.set_yticks([])
for side in ("left", "right", "top"):
    ax.spines[side].set_visible(False)
ax.spines["bottom"].set_color(GREY)

fig.savefig(OUT, dpi=200, facecolor="white")
