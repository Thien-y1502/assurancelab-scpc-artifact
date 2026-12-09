from pathlib import Path
import csv
import json
import sys
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

PAPER_DIR = Path(__file__).resolve().parents[2]
STUDIO_DIR = PAPER_DIR.parent / "_SHARED_Q1_STUDIO_V2"
sys.path.insert(0, str(STUDIO_DIR))

from q1_figure_kit import apply_style, style_axes, place_panel_top_legend, add_clean_lateral_callout, export_figure, OI

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=8.8, legend_font=8.5)

noise_csv = PAPER_DIR / "experiments" / "results" / "scpc_noise_sweep.csv"
ext_json = PAPER_DIR / "experiments" / "results" / "scpc_extended_audit.json"
with noise_csv.open("r", encoding="utf-8", newline="") as fh:
    n_rows = list(csv.DictReader(fh))
ext_data = json.loads(ext_json.read_text(encoding="utf-8"))

by_key = {(r["regime"], r["method"]): r for r in n_rows}

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(7.75, 3.45), gridspec_kw={"width_ratios": [1.15, 1.0]}, constrained_layout=True)

# Panel (a): Upstream guard-noise FER (5 seeds x 6,000 cases = 30,000/regime)
regimes = ["clean_guards", "fn_guard_2pct", "fn_guard_5pct", "fn_guard_10pct", "fn_guard_5pct_attr_5pct"]
reg_lbls = ["Clean\n(0%)", "FN\n2%", "FN\n5%", "FN\n10%", "FN 5%\n+Attr 5%"]
x = np.arange(len(regimes))

for m, leg_lbl, col, mk, ls in [
    ("SCPC", "SCPC", OI["blue"], "o", "-"),
    ("Ontology" + "Rule", "Ontology rule", OI["purple"], "s", "--"),
    ("Keyword" + "Match", "Keyword match", OI["vermilion"], "^", ":"),
]:
    vals = [float(by_key[(rg, m)]["false_equiv_pct"]) for rg in regimes]
    cis = [float(by_key[(rg, m)]["fer_tci95_half_pct"]) for rg in regimes]
    ax0.errorbar(x, vals, yerr=cis, fmt=f"{mk}{ls}", color=col, linewidth=1.7, markersize=5.2, capsize=3.2, label=leg_lbl, zorder=4)

ax0.set_xticks(x)
ax0.set_xticklabels(reg_lbls, fontsize=8.6)
ax0.set_ylim(-5, 72)
ax0.set_ylabel("False Equivalence Rate (% \u00b1 95% t-CI)", fontsize=9.0)
ax0.set_title(r"(a) Upstream Guard & Attribute Noise ($k = 5$)", fontsize=9.5, fontweight="bold", pad=7)
style_axes(ax0, grid="major")
ax0.xaxis.grid(False)

add_clean_lateral_callout(
    ax0,
    xy=(4.0, 3.0),
    xytext=(2.35, 19.0),
    text="SCPC leakage \u2264 2.17%\n(75.9% coverage retained)",
    color=OI["blue"],
    side="left",
    ha="center",
    shrinkB=6.0,
    fontsize=8.5,
)
place_panel_top_legend(ax0, ncol=3, title_above=True, fontsize=8.5, columnspacing=0.6, handlelength=1.4)

# Panel (b): 10-attribute cross-framework fixture (40 pairs)
fix10 = ext_data["ten_attribute_fixture"]
methods_b = ["SCPC", "Strict" + "Exact", "Ontology" + "Rule", "Keyword" + "Match"]
m_lbls_b = ["SCPC", "Strict\nExact", "Ontology\nRule", "Keyword\nMatch"]
cov10 = [float(fix10[m]["coverage_pct"]) for m in methods_b]
fer10 = [float(fix10[m]["false_equiv_pct"]) for m in methods_b]
agr10 = [float(fix10[m]["agreement_pct"]) for m in methods_b]

xb = np.arange(len(methods_b))
wb = 0.27
b0 = ax1.bar(xb - wb, cov10, width=wb, color=OI["blue"], edgecolor="#2C3E50", linewidth=0.7, label="Coverage (%)", zorder=3)
b1 = ax1.bar(xb, agr10, width=wb, color=OI["green"], edgecolor="#2C3E50", linewidth=0.7, label="Agreement (%)", zorder=3)
b2 = ax1.bar(xb + wb, fer10, width=wb, color=OI["vermilion"], edgecolor="#2C3E50", linewidth=0.7, label="False equiv. (%)", zorder=3)

for rect, val in list(zip(b0, cov10)) + list(zip(b1, agr10)) + list(zip(b2, fer10)):
    ax1.text(rect.get_x() + rect.get_width() / 2.0, val + 1.8, f"{val:.0f}" if val in (0.0, 100.0) else f"{val:.1f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", rotation=90)

ax1.set_xticks(xb)
ax1.set_xticklabels(m_lbls_b, fontsize=8.6)
ax1.set_ylim(0, 122)
ax1.set_yticks([0, 20, 40, 60, 80, 100])
ax1.set_ylabel("Percentage (%)", fontsize=9.0)
ax1.set_title("(b) 10-Attribute Schema Fixture (40 Pairs)", fontsize=9.5, fontweight="bold", pad=7)
style_axes(ax1, grid="major")
ax1.xaxis.grid(False)
place_panel_top_legend(ax1, ncol=2, title_above=True, fontsize=8.5, columnspacing=0.6, handlelength=1.4)

out_dir = Path(__file__).resolve().parent
overleaf_pdf = PAPER_DIR / "overleaf_package" / "fig7.pdf"
export_figure(
    fig,
    out_dir=out_dir,
    stem="fig7",
    overleaf_pdf=overleaf_pdf,
    source_csvs=[noise_csv],
    preset="ieee_journal",
    dpi=600,
    notes="Upstream guard-noise FER sweep across 30,000 pairs per regime and 10-attribute cross-framework fixture evaluation.",
)
plt.close(fig)
