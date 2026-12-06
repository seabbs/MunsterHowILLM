"""The fine-tuned model's Bremen nowcast against the final count.

Run with: uv run --with matplotlib scripts/finetune-bremen.py
Numbers from seabbs/bdbv-hub-modelling paper/main.qmd, Results,
"An example from the German development period", read 6 December 2026.
"""

from pathlib import Path

import matplotlib.pyplot as plt

TEAL = "#1f6f8b"
BRICK = "#b5432f"
GREY = "#6b6b6b"

OUT = Path(__file__).resolve().parent.parent / "figures"
OUT = OUT / "finetune-bremen.png"

NOWCAST, UPPER, FINAL = 350, 850, 120

fig, ax = plt.subplots(figsize=(7, 5.2))
ax.vlines(0, NOWCAST, UPPER, color=BRICK, lw=3, ls="--")
ax.scatter(0, NOWCAST, s=260, color=BRICK, zorder=3)
ax.scatter(1, FINAL, s=260, color=TEAL, zorder=3)
ax.text(0.12, NOWCAST, "nowcast 350", va="center", fontsize=15,
        color=BRICK)
ax.text(0.12, UPPER, "90% upper bound 850", va="center", fontsize=13,
        color=BRICK)
ax.text(1.12, FINAL, "final about 120", va="center", fontsize=15,
        color=TEAL)

ax.set_xlim(-0.4, 1.9)
ax.set_ylim(0, 920)
ax.set_xticks([0, 1], ["Fine-tuned model\n12 January 2022", "Final count"],
              fontsize=13)
ax.set_ylabel("Bremen hospitalisations, 7-day sum", fontsize=13,
              color=GREY)
ax.tick_params(colors=GREY)
for side in ("right", "top"):
    ax.spines[side].set_visible(False)

fig.savefig(OUT, dpi=150, bbox_inches="tight", facecolor="white")
