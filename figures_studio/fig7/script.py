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

from q1_figure_kit import apply_style, style_axes, export_figure, ortho_callout, OI

apply_style(preset="ieee_journal", base_font=9.5, title_font=10.0, tick_font=8.8, legend_font=8.6)

noise_csv = PAPER_DIR / "experiments" / "results" / "scpc_noise_sweep.csv"
ext_json = PAPER_DIR / "experiments" / "results" / "scpc_extended_audit.json"
with noise_csv.open("r", encoding="utf-8", newline="") as fh:
    n_rows = list(csv.DictReader(fh))
ext_data = json.loads(ext_json.read_text(encoding="utf-8"))

by_key = {(r["regime"], r["method"]): r for r in n_rows}

fig, (ax0, ax1) = plt.subplots(1, 2, figsize=(7.45, 3.30), gridspec_kw={"width_ratios": [1.15, 1.0]})
fig.subplots_adjust(left=0.085, right=0.985, top=0.79, bottom=0.22, wspace=0.28)

# Panel (a): Upstream guard-noise FER (5 seeds x 6,000 cases = 30,000/regime)
regimes = ["clean_guards", "fn_guard_2pct", "fn_guard_5pct", "fn_guard_10pct", "fn_guard_5pct_attr_5pct"]
reg_lbls = ["Clean\n(0%)", "FN\n2%", "FN\n5%", "FN\n10%", "FN 5%\n+Attr 5%"]
x = np.arange(len(regimes))

for m, col, mk, ls in [
    ("SCPC", OI["blue"], "o", "-"),
    ("OntologyRule", OI["purple"], "s", "--"),
    ("KeywordMatch", OI["vermilion"], "^", ":"),
]:
    vals = [float(by_key[(rg, m)]["false_equiv_pct"]) for rg in regimes]
    cis = [float(by_key[(rg, m)]["fer_tci95_half_pct"]) for rg in regimes]
    ax0.errorbar(x, vals, yerr=cis, fmt=f"{mk}{ls}", color=col, linewidth=1.7, markersize=5.2, capsize=3.2, zorder=4)

ax0.set_xticks(x)
ax0.set_xticklabels(reg_lbls, fontsize=8.6)
ax0.set_ylim(-5, 72)
ax0.set_ylabel("False Equivalence Rate (% \u00b1 95% t-CI)", fontsize=9.0)
ax0.set_title("(a) Upstream Guard & Attribute Noise (k = 5)", fontsize=9.5, fontweight="bold", pad=7)
style_axes(ax0, grid="major")
ax0.xaxis.grid(False)

ortho_callout(
    ax0,
    "SCPC leakage \u2264 2.17%\n(75.9% coverage retained)",
    xy=(4.0, 2.5),
    xytext=(2.35, 19.0),
    color=OI["blue"],
    mode="hv",
    fontsize=8.6,
    ha="center",
)

# Panel (b): 10-attribute cross-framework fixture (40 pairs)
fix10 = ext_data["ten_attribute_fixture"]
methods_b = ["SCPC", "StrictExact", "OntologyRule", "KeywordMatch"]
m_lbls_b = ["SCPC", "Strict\nExact", "Ontology\nRule", "Keyword\nMatch"]
cov10 = [float(fix10[m]["coverage_pct"]) for m in methods_b]
fer10 = [float(fix10[m]["false_equiv_pct"]) for m in methods_b]
agr10 = [float(fix10[m]["agreement_pct"]) for m in methods_b]

xb = np.arange(len(methods_b))
wb = 0.27
ax1.bar(xb - wb, cov10, width=wb, color=OI["blue"], edgecolor="#2C3E50", linewidth=0.7, zorder=3)
ax1.bar(xb, agr10, width=wb, color=OI["green"], edgecolor="#2C3E50", linewidth=0.7, zorder=3)
ax1.bar(xb + wb, fer10, width=wb, color=OI["vermilion"], edgecolor="#2C3E50", linewidth=0.7, zorder=3)

ax1.text(0, 102.5, "100%", ha="center", va="bottom", fontsize=8.6, fontweight="bold")
ax1.text(0 + wb, 2.5, "0%", ha="center", va="bottom", fontsize=8.6, fontweight="bold")
ax1.text(1 - wb - 0.03, 19.5, "17.5%", ha="center", va="bottom", fontsize=8.6, fontweight="bold")

ax1.set_xticks(xb)
ax1.set_xticklabels(m_lbls_b, fontsize=8.6)
ax1.set_ylim(0, 122)
ax1.set_ylabel("Percentage (%)", fontsize=9.0)
ax1.set_title("(b) 10-Attribute Schema Fixture (40 Pairs)", fontsize=9.5, fontweight="bold", pad=7)
style_axes(ax1, grid="major")
ax1.xaxis.grid(False)

handles = [
    Patch(facecolor=OI["blue"], edgecolor="#2C3E50", linewidth=0.7, label="SCPC / Coverage (%)"),
    Patch(facecolor=OI["green"], edgecolor="#2C3E50", linewidth=0.7, label="Oracle Agreement (%)"),
    Patch(facecolor=OI["vermilion"], edgecolor="#2C3E50", linewidth=0.7, label="False Equivalence (%)"),
    Patch(facecolor=OI["purple"], edgecolor="#2C3E50", linewidth=0.7, label="OntologyRule FER (%)"),
]
fig.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.51, 0.975), ncol=4, frameon=False, fontsize=8.6, columnspacing=0.9)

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
