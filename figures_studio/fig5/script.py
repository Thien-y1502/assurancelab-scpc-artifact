#!/usr/bin/env python3
"""Generate Figure 5 (29_J52): Density Coverage by Method and Seed-Block Stability."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig5.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.5)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
mrows = [r for r in rows if r["panel"] == "method_density"]
srows = [r for r in rows if r["panel"] == "seed_density"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.2), constrained_layout=True)

x = np.arange(3)
mstyles = {
    "SCPC": (OI["blue"], "-", "s", 6.5),
    "Strict exact": ("#475569", "-", "o", 6.0),
    "Ontology rule": (OI["gold"], "--", "D", 5.8),
    "Keyword match": (OI["orange"], ":", "^", 6.0),
    "Untyped crosswalk": (OI["purple"], "-.", "v", 6.0),
}
for r in mrows:
    m = r["key"]
    c, ls, mk, ms = mstyles[m]
    vals = [float(r["sparse"]), float(r["base"]), float(r["dense"])]
    ax1.plot(x, vals, color=c, linestyle=ls, marker=mk, markersize=ms, linewidth=1.6, label=m, zorder=4)

ax1.axhline(70.0, color="#64748B", linestyle=":", linewidth=1.1, zorder=1)
ax1.text(1.45, 65.5, "70% target", fontsize=8.5, color="#475569")
ax1.set_xticks(x)
ax1.set_xticklabels(["Sparse (0.20)", "Base (0.55)", "Dense (0.80)"])
ax1.set_ylim(10, 105)
ax1.set_xlabel("Attribute inclusion probability")
ax1.set_ylabel("Non-informative coverage (%)")
ax1.set_title("(a) Coverage across densities")
qk.style_axes(ax1)

h1, l1 = ax1.get_legend_handles_labels()
fig.legend(
    h1, l1, loc="outside upper center", ncol=3, frameon=False,
    columnspacing=0.9, handletextpad=0.35, fontsize=8.5,
)

# Panel (b): Seed-by-density SCPC coverage stability
sstyles = [
    ("101", OI["blue"], "-", "o"),
    ("211", OI["green"], "--", "s"),
    ("307", OI["gold"], "-.", "^"),
    ("401", OI["orange"], ":", "D"),
    ("503", OI["purple"], "-", "v"),
]
for sd_str, c, ls, mk in sstyles:
    r = next(x for x in srows if x["key"] == sd_str)
    vals = [float(r["sparse"]), float(r["base"]), float(r["dense"])]
    ax2.plot(x, vals, color=c, linestyle=ls, marker=mk, markersize=5.2, linewidth=1.35, label=f"Seed {sd_str}", zorder=4)

ax2.set_xticks(x)
ax2.set_xticklabels(["Sparse", "Base", "Dense"])
ax2.set_ylim(62, 88)
ax2.set_xlabel("Density regime (2,000 cases/seed)")
ax2.set_ylabel("SCPC coverage (%)")
ax2.set_title("(b) Seed-block SCPC stability")
qk.style_axes(ax2)
ax2.legend(loc="lower right", frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.5)

qk.export_figure(
    fig, OUT, "fig5", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure for density coverage and five-seed stability.",
)
print("Generated V2 fig5")
