#!/usr/bin/env python3
"""Generate Figure 4 (29_J52): Relation-Class Mix Across Regimes and Uniform Enumeration."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig4.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.5)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
reg_rows = [r for r in rows if r["panel"] == "regime_mix"]
enum_rows = [r for r in rows if r["panel"] == "enum_vs_sim"]

cats = [
    ("equivalent", "Equivalent", OI["blue"], ""),
    ("refines", "Refines", OI["green"], ""),
    ("overlap", "Overlap", OI["gold"], ""),
    ("conflicts", "Conflicts", OI["orange"], "//"),
    ("informative", "Informative", "#CBD5E1", ""),
]

fig, (ax1, ax2) = plt.subplots(
    1, 2, figsize=(7.4, 3.25), gridspec_kw={"width_ratios": [1.05, 1.15]}, constrained_layout=True
)

# Panel (a): Regime mix across Sparse/Base/Dense
x1 = np.arange(len(reg_rows))
bottom = np.zeros(len(reg_rows))
for key, lbl, col, pat in cats:
    vals = np.array([float(r[key]) for r in reg_rows])
    ax1.bar(x1, vals, bottom=bottom, width=0.54, color=col, edgecolor="#222222", linewidth=0.45, hatch=pat, label=lbl, zorder=3)
    bottom += vals
ax1.set_xticks(x1)
ax1.set_xticklabels([r["group"] for r in reg_rows])
ax1.set_ylim(0, 105)
ax1.set_ylabel("Share of cases (%)")
ax1.set_title("(a) SCPC relation mix by density")
qk.style_axes(ax1)
ax1.grid(axis="x", visible=False)

# Panel (b): Grouped comparison Enumerated (4,096) vs Simulated (30,000)
xc = np.arange(len(cats))
w = 0.36
enum_v = [float(enum_rows[0][k]) for k, *_ in cats]
sim_v = [float(enum_rows[1][k]) for k, *_ in cats]
ax2.bar(xc - w / 2, enum_v, width=w, color=OI["sky"], edgecolor="#222222", linewidth=0.5, label="Uniform enum. (N=4,096)", zorder=3)
ax2.bar(xc + w / 2, sim_v, width=w, color=OI["blue"], edgecolor="#222222", linewidth=0.5, label="Simulated (N=30,000)", zorder=3)
for i in range(len(cats)):
    ax2.text(i - w / 2, enum_v[i] + 1.0, f"{enum_v[i]:.1f}", ha="center", va="bottom", fontsize=8.5)
    ax2.text(i + w / 2, sim_v[i] + 1.0, f"{sim_v[i]:.1f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
ax2.set_xticks(xc)
ax2.set_xticklabels([lbl for _, lbl, *_ in cats], rotation=22, ha="right", fontsize=8.5)
ax2.set_ylim(0, 59)
ax2.set_ylabel("Relation share (%)")
ax2.set_title("(b) Enumeration vs. generator shares")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
ax2.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="#CBD5E1", fontsize=8.5)

h1, l1 = ax1.get_legend_handles_labels()
fig.legend(
    h1, l1, loc="outside upper center", ncol=5, frameon=False,
    columnspacing=0.9, handletextpad=0.35, fontsize=8.5,
)

qk.export_figure(
    fig, OUT, "fig4", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure comparing relation-class mix across densities and uniform enumeration.",
)
print("Generated V2 fig4")
