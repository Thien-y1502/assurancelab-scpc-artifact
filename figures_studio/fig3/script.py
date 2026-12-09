#!/usr/bin/env python3
"""Generate Figure 3 (29_J52): Trade-Off Pareto, Correct vs. Raw Coverage, and Error Anatomy."""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent
PAPER_DIR = OUT.parents[1]
OVERLEAF_PDF = PAPER_DIR / "overleaf_package" / "fig3.pdf"

for cand in (OUT.parent, PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"):
    if (cand / "q1_figure_kit.py").is_file():
        sys.path.insert(0, str(cand))
        break
import q1_figure_kit as qk

qk.apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=9.0, legend_font=8.5)
OI = qk.OI

rows = list(csv.DictReader((OUT / "plot_data.csv").open(encoding="utf-8")))
prows = [r for r in rows if r["panel"] == "pareto_cov"]
arows = [r for r in rows if r["panel"] == "anatomy"]

fig, axes = plt.subplots(
    1, 3, figsize=(8.2, 3.30), gridspec_kw={"width_ratios": [1.05, 1.05, 1.05]}, constrained_layout=True
)

# Panel (a): Coverage vs. False-Equivalence Trade-off
ax1 = axes[0]
styles = {
    "SCPC": (OI["blue"], "s", 7.8),
    "Strict exact": ("#475569", "o", 7.2),
    "Ontology rule": (OI["gold"], "D", 7.2),
    "Keyword match": (OI["orange"], "^", 7.5),
    "Untyped crosswalk": (OI["purple"], "v", 7.5),
}
for r in prows:
    m = r["method"]
    c, mk, ms = styles[m]
    cov = float(r["v1"])
    fer = float(r["v2"])
    ax1.plot(cov, fer, marker=mk, markersize=ms, color=c, markeredgecolor="#111827", markeredgewidth=0.5, linestyle="None", zorder=4)

qk.add_clean_lateral_callout(ax1, xy=(76.57, 0.0), xytext=(56.0, 15.0), text="SCPC\n(76.6%, 0.0%)", color=OI["blue"], side="left", ha="center", shrinkB=6.0, fontsize=8.5)
qk.add_clean_lateral_callout(ax1, xy=(22.68, 0.0), xytext=(39.0, 56.0), text="Strict exact\n(22.7%, 0.0%)", color="#475569", side="right", ha="center", shrinkB=6.0, fontsize=8.5)
ax1.text(88.5, 31.1, "Ontology (31.1%)", ha="right", va="center", fontsize=8.5, color=OI["gold"])
ax1.text(88.5, 43.0, "Keyword (43.0%)", ha="right", va="center", fontsize=8.5, color=OI["orange"])
ax1.text(88.5, 69.0, "Untyped (69.0%)", ha="right", va="center", fontsize=8.5, color=OI["purple"])

ax1.set_xlim(10, 102)
ax1.set_ylim(-6, 79)
ax1.set_xlabel("Non-informative coverage (%)")
ax1.set_ylabel("False-equivalence rate (%)")
ax1.set_title("(a) Safety vs. coverage trade-off")
qk.style_axes(ax1)

# Panel (b): Correct vs. Total Non-Residual Coverage (%)
ax2 = axes[1]
mx = np.arange(len(prows))
raw_cov = np.array([float(r["v1"]) for r in prows])
cor_cov = np.array([float(r["v3"]) for r in prows])
err_cov = raw_cov - cor_cov

ax2.bar(mx, cor_cov, width=0.58, color=OI["blue"], edgecolor="#222222", linewidth=0.5, label="Ref.-consistent", zorder=3)
ax2.bar(mx, err_cov, bottom=cor_cov, width=0.58, color=OI["vermilion"], edgecolor="#222222", linewidth=0.5, hatch="//", label="Mislabeled", zorder=3)
for i in range(len(prows)):
    ax2.text(i, cor_cov[i] / 2.0, f"{cor_cov[i]:.1f}%", ha="center", va="center", fontsize=8.5, fontweight="bold", color="white", rotation=90)
ax2.set_xticks(mx)
ax2.set_xticklabels(["SCPC", "Exact", "Ontology", "Keyword", "Untyped"], rotation=26, ha="right", fontsize=8.5)
ax2.set_ylim(0, 108)
ax2.set_yticks([0, 25, 50, 75, 100])
ax2.set_ylabel("Share of 30,000 cases (%)")
ax2.set_title("(b) Correct vs. raw coverage")
qk.style_axes(ax2)
ax2.grid(axis="x", visible=False)
qk.place_panel_top_legend(ax2, ncol=2, title_above=True, fontsize=8.5, columnspacing=0.6, handlelength=1.4)

# Panel (c): False-Equivalence Error Anatomy (3 permissive comparators)
ax3 = axes[2]
ax_idx = np.arange(len(arows))
v_ref = np.array([float(r["v1"]) / 1000.0 for r in arows])
v_ov = np.array([float(r["v2"]) / 1000.0 for r in arows])
v_inf = np.array([float(r["v3"]) / 1000.0 for r in arows])
v_con = np.array([float(r["v4"]) / 1000.0 for r in arows])

ax3.bar(ax_idx, v_inf, width=0.55, color="#475569", edgecolor="#222222", linewidth=0.5, label=r"Scope ($s=0$)", zorder=3)
ax3.bar(ax_idx, v_con, bottom=v_inf, width=0.55, color=OI["orange"], edgecolor="#222222", linewidth=0.5, hatch="..", label=r"Conflict ($c=1$)", zorder=3)
ax3.bar(ax_idx, v_ov, bottom=v_inf + v_con, width=0.55, color=OI["gold"], edgecolor="#222222", linewidth=0.5, label="Overlap", zorder=3)
ax3.bar(ax_idx, v_ref, bottom=v_inf + v_con + v_ov, width=0.55, color=OI["green"], edgecolor="#222222", linewidth=0.5, label="Refines", zorder=3)

tots = v_inf + v_con + v_ov + v_ref
for i, t in enumerate(tots):
    ax3.text(i, t + 0.5, f"{t*1000:,.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold")
ax3.set_xticks(ax_idx)
ax3.set_xticklabels(["Ontology", "Keyword", "Untyped"], rotation=15, ha="center", fontsize=8.5)
ax3.set_ylim(0, 26.5)
ax3.set_ylabel("False-equivalence count (thousands)")
ax3.set_title("(c) False-equivalence error sources")
qk.style_axes(ax3)
ax3.grid(axis="x", visible=False)
qk.place_panel_top_legend(ax3, ncol=2, title_above=True, fontsize=8.5, columnspacing=0.6, handlelength=1.4)

qk.export_figure(
    fig, OUT, "fig3", overleaf_pdf=OVERLEAF_PDF,
    source_csvs=[OUT / "plot_data.csv"], preset="ieee_journal", dpi=600,
    notes="V2 IEEE STIX figure unifying coverage-error Pareto, correct coverage, and false-equivalence anatomy.",
)
print("Generated V2 fig3")
