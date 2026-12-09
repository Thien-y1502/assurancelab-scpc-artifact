#!/usr/bin/env python3
"""Generate Figure 6 (29_J52): Guard-Removal False Equivalences and Scope Negative Control."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig6.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.5)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
arows = [r for r in rows if r["panel"] == "ablation"]
nrows = [r for r in rows if r["panel"] == "neg_control"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.16, 3.0), constrained_layout=True)

# Panel (a): Guard removal false equivalences
ax = np.arange(len(arows))
counts = [int(r["v1"]) for r in arows]
shares = [float(r["v2"]) for r in arows]
cols = [OI["blue"], OI["gold"], OI["orange"]]
bars1 = ax1.bar(ax, counts, width=0.54, color=cols, edgecolor="#222222", linewidth=0.5, zorder=3)
for i, b in enumerate(bars1):
    h = b.get_height()
    ax1.text(b.get_x() + b.get_width() / 2, h + 160, f"{counts[i]:,}\n({shares[i]:.2f}%)", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
ax1.set_xticks(ax)
ax1.set_xticklabels(["Complete\nSCPC", "Scope\ndisabled", "Conflict\ndisabled"])
ax1.set_ylim(0, 7400)
ax1.set_ylabel(r"False-equivalence count ($N = 30{,}000$)")
ax1.set_title("(a) Guard-removal intervention")
qk.style_axes(ax1)
ax1.grid(axis="x", visible=False)

# Panel (b): Scope negative control rate (%)
bx = np.arange(len(nrows))
vals = [float(r["v1"]) for r in nrows]
bcols = [OI["blue"], "#475569", OI["gold"], OI["orange"], OI["purple"]]
bars2 = ax2.bar(bx, vals, width=0.56, color=bcols, edgecolor="#222222", linewidth=0.5, zorder=3)
for i, b in enumerate(bars2):
    h = b.get_height()
    ax2.text(b.get_x() + b.get_width() / 2, h + 2.5, f"{h:.0f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
ax2.set_xticks(bx)
ax2.set_xticklabels(["SCPC", "Exact", "Ontology", "Keyword", "Untyped"], rotation=24, ha="right", fontsize=8.5)
ax2.set_ylim(0, 118)
ax2.set_ylabel("Scope negative control rate (%)")
ax2.set_title(r"(b) Scope negative control ($s=0$)")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)

qk.export_figure(
    fig, OUT, "fig6", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure for guard-removal ablation counts and scope negative control.",
)
print("Generated V2 fig6")
