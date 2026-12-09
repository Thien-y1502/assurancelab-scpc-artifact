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

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.65, 3.35), constrained_layout=True)

x = np.arange(3)
mstyles = {
    "SCPC": (OI["blue"], "-", "s", 6.5, "SCPC"),
    "Strict exact": ("#475569", "-", "o", 6.0, "Strict exact"),
    "Ontology rule": (OI["gold"], "--", "D", 5.8, "Ontology / Keyword / Untyped"),
    "Keyword match": (OI["orange"], ":", "^", 6.0, "_nolegend_"),
    "Untyped crosswalk": (OI["purple"], "-.", "v", 6.0, "_nolegend_"),
}
for r in mrows:
    m = r["key"]
    c, ls, mk, ms, leg_lbl = mstyles[m]
    vals = [float(r["sparse"]), float(r["base"]), float(r["dense"])]
    ax1.plot(x, vals, color=c, linestyle=ls, marker=mk, markersize=ms, linewidth=1.7, label=leg_lbl, zorder=4)

ax1.axhline(70.0, color="#64748B", linestyle=":", linewidth=1.1, zorder=1)
ax1.text(1.45, 62.5, "70% target", fontsize=8.5, color="#475569")
ax1.text(1.0, 102.0, "Ontology, Keyword, Untyped coincident", ha="center", va="bottom", fontsize=8.5, color="#555555")
ax1.set_xticks(x)
ax1.set_xticklabels(["Sparse (0.20)", "Base (0.55)", "Dense (0.80)"])
ax1.set_ylim(10, 112)
ax1.set_yticks([20, 40, 60, 80, 100])
ax1.set_xlabel("Attribute inclusion probability")
ax1.set_ylabel("Non-informative coverage (%)")
ax1.set_title("(a) Coverage across densities")
qk.style_axes(ax1)
qk.place_panel_top_legend(ax1, ncol=2, title_above=True, fontsize=8.5, columnspacing=0.7, handlelength=1.5)

# Panel (b): 5-seed SCPC coverage mean & min-max envelope across density regimes
seed_mat = np.array([[float(r["sparse"]), float(r["base"]), float(r["dense"])] for r in srows])
s_mean = seed_mat.mean(axis=0)
s_min = seed_mat.min(axis=0)
s_max = seed_mat.max(axis=0)

ax2.fill_between(x, s_min, s_max, color=OI["sky"], alpha=0.30, label="5-seed min\u2013max range", zorder=2)
for idx_s in range(len(seed_mat)):
    ax2.plot(x, seed_mat[idx_s], color="#94A3B8", linestyle="-", linewidth=0.9, alpha=0.7, zorder=3)
ax2.plot(x, s_mean, color=OI["blue"], linestyle="-", marker="s", markersize=6.0, linewidth=2.0, label="5-seed mean SCPC", zorder=5)

ax2.set_xticks(x)
ax2.set_xticklabels(["Sparse", "Base", "Dense"])
ax2.set_ylim(62, 88)
ax2.set_xlabel("Density regime (2,000 cases/seed)")
ax2.set_ylabel("SCPC coverage (%)")
ax2.set_title("(b) Seed-block SCPC stability (5 seeds)")
qk.style_axes(ax2)
qk.place_panel_top_legend(ax2, ncol=2, title_above=True, fontsize=8.5, columnspacing=0.7, handlelength=1.4)

qk.export_figure(
    fig, OUT, "fig5", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure for density coverage and five-seed stability.",
)
print("Generated V2 fig5")
