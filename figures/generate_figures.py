#!/usr/bin/env python3
"""Generate publication-grade PNG figures from verified repository data.

Produces:
  - figures/bounds_overview.png
  - figures/q12_forest_matrix.png
"""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"

# Colorblind-safe scientific palette
NAVY = "#14283E"
SLATE = "#52697C"
LIGHT_GRID = "#E3EAF0"
TEAL = "#00726B"
BLUE = "#1E5AA8"
SKY = "#2E86C1"
AMBER = "#C25B1A"
PURPLE = "#6A3D9A"
GREY_PRIOR = "#7B8A97"
BG_BAND = "#EDF6F5"


def optimize_png(path: Path, max_colors: int = 128) -> int:
    """Quantize PNG cleanly to keep file size compact (<= 150 KB) with crisp edges."""
    img = Image.open(path).convert("RGBA")
    quantized = img.quantize(colors=max_colors, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    quantized.save(path, format="PNG", optimize=True)
    return path.stat().st_size


def make_bounds_overview() -> Path:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.9,
    })

    fig, ax = plt.subplots(figsize=(10.6, 6.0), dpi=180)
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    # Shaded region indicating complete verification of Kirtisoglu Conjecture 5.1(i) for all d <= 15
    ax.axvspan(2.6, 15.45, color=BG_BAND, alpha=0.80, zorder=0)
    ax.axvline(15.45, color=TEAL, linestyle=":", linewidth=1.2, alpha=0.75, zorder=1)
    ax.text(
        15.15, 2.75,
        "Kirtisoglu Conjecture 5.1(i)\nverified for all d <= 15\n(newly: d = 7..12, 15)",
        ha="right", va="bottom", fontsize=8.4, color=TEAL, fontweight="bold",
        bbox=dict(boxstyle="round,pad=0.38", facecolor="white", edgecolor="#9CCAC6", linewidth=0.9),
        zorder=8,
    )

    # Step curves for d = 3..25
    ds = np.arange(3, 26)
    lb = ds // 2 + 2
    conj = (ds + 1) // 2 + 2

    ax.step(
        ds, lb, where="mid", color=AMBER, linestyle="--", linewidth=1.8, zorder=2,
        label="Lower bound: floor(d/2) + 2 (Fertin-Godard-Raspaud 2003)",
    )
    ax.step(
        ds, conj, where="mid", color=PURPLE, linestyle=":", linewidth=1.8, zorder=2,
        label="Kirtisoglu Conj. 5.1(i): ceil(d/2) + 2 (arXiv:2612.31272)",
    )

    # Previously published exact values for context (d = 3, 4, 6, 14)
    prev_exact = [(3, 4), (4, 4), (6, 5), (14, 9)]
    ax.scatter(
        [d for d, _ in prev_exact], [k for _, k in prev_exact],
        s=44, marker="s", facecolors="#CFD8DF", edgecolors=SLATE, linewidths=1.0, zorder=4,
        label="Prior known exact (Q3, Q4, Q6: FGR 2003; Q14: Kirtisoglu 2026)",
    )

    # Q5 reproduction (prior = 4, verified = 4)
    ax.scatter(
        [5], [4], s=84, marker="s", facecolors="white", edgecolors=TEAL, linewidths=2.0, zorder=6,
        label="Reproduction of known exact: Q5 = 4 (FGR 2003 Table 1)",
    )

    # (d, prior_upper, verified_k, category)
    rows = [
        (7, 8, 5, "exact"),
        (8, 8, 6, "exact"),
        (9, 8, 7, "subcube"),
        (10, 8, 7, "exact"),
        (11, 9, 8, "subcube"),
        (12, 9, 8, "exact"),
        (15, 13, 10, "upper"),
        (17, 15, 12, "upper"),
        (21, 16, 14, "upper"),
        (25, 17, 16, "upper"),
    ]

    prior_x = [r[0] for r in rows]
    prior_y = [r[1] for r in rows]
    for d, prior_k, new_k, cat in rows:
        seg_color = TEAL if cat == "exact" else (SKY if cat == "subcube" else BLUE)
        ax.plot([d, d], [new_k, prior_k], color=seg_color, linewidth=1.6, alpha=0.65, zorder=3)

    ax.scatter(
        prior_x, prior_y, s=56, marker="o", facecolors="white", edgecolors=GREY_PRIOR,
        linewidths=1.5, zorder=5,
        label="Corrected prior upper baseline (JM 2008; KO 2018; Kirtisoglu 2026)",
    )

    # 4 new exact values
    ex_x = [r[0] for r in rows if r[3] == "exact"]
    ex_y = [r[2] for r in rows if r[3] == "exact"]
    ax.scatter(
        ex_x, ex_y, s=96, marker="o", facecolors=TEAL, edgecolors="white", linewidths=1.0, zorder=7,
        label="4 new exact values: Q7=5, Q8=6, Q10=7, Q12=8",
    )

    # 2 induced subcube restrictions (Q9, Q11)
    sub_x = [r[0] for r in rows if r[3] == "subcube"]
    sub_y = [r[2] for r in rows if r[3] == "subcube"]
    ax.scatter(
        sub_x, sub_y, s=78, marker="D", facecolors="white", edgecolors=SKY, linewidths=2.0, zorder=6,
        label="Induced subcube restrictions: Q9<=7 (Q10), Q11<=8 (Q12)",
    )

    # 4 new improved upper bounds (doubled from Q7, Q8, Q10, Q12)
    up_x = [r[0] for r in rows if r[3] == "upper"]
    up_y = [r[2] for r in rows if r[3] == "upper"]
    ax.scatter(
        up_x, up_y, s=100, marker="^", facecolors=BLUE, edgecolors="white", linewidths=0.9, zorder=7,
        label="4 new upper bounds: Q15<=10, Q17<=12, Q21<=14, Q25<=16",
    )

    # Non-overlapping data-coordinate annotations placed cleanly in open whitespace
    label_box = dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#D8E2E8", linewidth=0.6, alpha=0.95)
    ann_specs = [
        ((5, 4), (4.6, 2.75), "Q5=4\n(2003 repro)", TEAL, "center"),
        ((7, 5), (7.0, 3.45), "Q7=5 (-3)", TEAL, "center"),
        ((8, 6), (8.35, 4.45), "Q8=6 (-2)", TEAL, "center"),
        ((10, 7), (10.35, 5.45), "Q10=7 (-1)", TEAL, "center"),
        ((12, 8), (12.45, 6.45), "Q12=8 (-1)", TEAL, "center"),
        ((9, 7), (9.0, 10.35), "Q9<=7\n(subcube)", SKY, "center"),
        ((11, 8), (11.55, 11.25), "Q11<=8\n(subcube)", SKY, "center"),
        ((15, 10), (16.55, 7.65), "Q15<=10\n(-3 vs 13)", BLUE, "left"),
        ((17, 12), (18.4, 9.25), "Q17<=12 (-3 vs 15;\n+1 vs Conj. 5.1(i))", BLUE, "left"),
        ((21, 14), (21.3, 10.85), "Q21<=14 (-2 vs 16;\n+1 vs Conj. 5.1(i))", BLUE, "left"),
        ((25, 16), (25.6, 12.45), "Q25<=16 (-1 vs 17;\n+1 vs Conj. 5.1(i))", BLUE, "right"),
    ]
    for (x, y), (tx, ty), text, color, ha in ann_specs:
        ax.annotate(
            text,
            xy=(x, y),
            xytext=(tx, ty),
            fontsize=7.6,
            fontweight="bold",
            color=color,
            ha=ha,
            va="center",
            bbox=label_box,
            arrowprops=dict(arrowstyle="-", color=color, lw=0.85, alpha=0.65, shrinkA=2, shrinkB=5),
            zorder=9,
        )

    # Prior baseline small numbers cleanly above key open circles
    for d, prior_k in [(7, 8), (15, 13), (17, 15), (21, 16), (25, 17)]:
        ax.annotate(
            str(prior_k),
            xy=(d, prior_k),
            xytext=(0, 7),
            textcoords="offset points",
            fontsize=7.6,
            color=GREY_PRIOR,
            ha="center",
            va="bottom",
            fontweight="bold",
        )

    ax.set_xlim(2.4, 26.1)
    ax.set_ylim(2.1, 18.4)
    ax.set_xticks(range(3, 26))
    ax.set_yticks(range(3, 19))
    ax.grid(True, color=LIGHT_GRID, linewidth=0.7, zorder=0)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    ax.set_xlabel("Hypercube dimension d (Q_d)", fontsize=10.2, fontweight="bold", color=NAVY, labelpad=7)
    ax.set_ylabel("Acyclic vertex chromatic number a(Q_d)", fontsize=10.2, fontweight="bold", color=NAVY, labelpad=7)
    ax.set_title(
        "Hypercube Acyclic Chromatic Numbers (Q_3 to Q_25): Four New Exact Values and Four Improved Upper Bounds",
        fontsize=10.5, fontweight="bold", color=NAVY, pad=12, loc="left",
    )

    leg = ax.legend(
        loc="upper left",
        fontsize=7.5,
        frameon=True,
        facecolor="white",
        edgecolor="#CFD8DF",
        framealpha=0.97,
        borderpad=0.55,
        labelspacing=0.42,
    )
    leg.set_zorder(10)

    fig.text(
        0.015, 0.012,
        "Baselines: Fertin-Godard-Raspaud (2003) Table 1 (Q5=4, Q6=5) & Thm 4 (lower bound); "
        "Jamison-Matthews (2008) Table 3 & Thm 2/4/6;\n"
        "Kokkala-Ostergard (2018) square colorings (Q15<=13, Q17<=15); "
        "Kirtisoglu (2026) arXiv:2612.31272 (Cor. 3.2/3.3, Thm 2.4, Conj. 5.1(i)).",
        fontsize=7.1, color=SLATE,
    )

    plt.tight_layout(rect=[0, 0.055, 1, 1])
    out = FIG_DIR / "bounds_overview.png"
    fig.savefig(out, dpi=180)
    plt.close(fig)
    size = optimize_png(out, max_colors=128)
    print(f"Wrote {out} ({size} bytes)")
    return out


def make_q12_forest_matrix() -> Path:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": SLATE,
        "axes.linewidth": 0.9,
    })

    pairs_by_d: dict[int, list[tuple[int, int, int, int]]] = {}
    with (DATA_DIR / "pairs.csv").open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            d = int(row["d"])
            pairs_by_d.setdefault(d, []).append((
                int(row["first"]),
                int(row["second"]),
                int(row["edges"]),
                int(row["components_including_isolates"]),
            ))

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(10.5, 4.9), dpi=180, gridspec_kw={"width_ratios": [1.08, 1.0]}
    )
    fig.patch.set_facecolor("white")

    # Panel A: Q12 8x8 color-pair edge matrix
    mat = np.zeros((8, 8), dtype=int)
    for i, j, edges, _ in pairs_by_d[12]:
        mat[i, j] = edges
        mat[j, i] = edges

    ax1.set_xlim(-0.5, 7.5)
    ax1.set_ylim(7.5, -0.5)
    ax1.set_aspect("equal")
    for i in range(8):
        for j in range(8):
            val = mat[i, j]
            if i == j:
                fc = "#EEF2F5"
            elif val == 896:
                fc = TEAL
            else:
                fc = "#B8DFDA"
            rect = mpatches.Rectangle(
                (j - 0.46, i - 0.46), 0.92, 0.92, facecolor=fc, edgecolor="white", linewidth=1.2
            )
            ax1.add_patch(rect)
            if i != j:
                tc = "white" if val == 896 else NAVY
                ax1.text(j, i, str(val), ha="center", va="center", fontsize=8.8, fontweight="bold", color=tc)

    ax1.set_xticks(range(8))
    ax1.set_yticks(range(8))
    ax1.set_xticklabels([f"c{i}" for i in range(8)], fontsize=8.5, color=NAVY, fontweight="bold")
    ax1.set_yticklabels([f"c{i}" for i in range(8)], fontsize=8.5, color=NAVY, fontweight="bold")
    ax1.tick_params(length=0)
    for spine in ax1.spines.values():
        spine.set_visible(False)
    ax1.set_title("A. Q_12 (k = 8) Color-Pair Induced Forest Edges", fontsize=10.2, fontweight="bold", color=NAVY, pad=10)
    ax1.set_xlabel(
        "24 pairs: 896 edges (128 components); 4 pairs: 768 edges (256 components)\n"
        "All 8 classes have 512 vertices; total = 24,576 edges, 0 cycles",
        fontsize=7.8, color=SLATE, labelpad=8,
    )

    # Panel B: Forest saturation across the 4 new exact witnesses
    exact_dims = [7, 8, 10, 12]
    positions = np.arange(len(exact_dims))
    means = []
    mins = []
    maxs = []
    for d in exact_dims:
        ratios = [100.0 * edges / (edges + comps - 1) for _, _, edges, comps in pairs_by_d[d]]
        means.append(float(np.mean(ratios)))
        mins.append(float(np.min(ratios)))
        maxs.append(float(np.max(ratios)))

    ax2.set_facecolor("white")
    ax2.grid(True, axis="y", color=LIGHT_GRID, linewidth=0.7, zorder=0)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    rng = np.random.default_rng(42)
    for idx, d in enumerate(exact_dims):
        ratios = [100.0 * edges / (edges + comps - 1) for _, _, edges, comps in pairs_by_d[d]]
        jitter = rng.uniform(-0.14, 0.14, size=len(ratios))
        ax2.scatter(
            np.full(len(ratios), idx) + jitter, ratios,
            s=22, color="#6BB0DB", alpha=0.76, edgecolors=BLUE, linewidths=0.5, zorder=3,
            label="Individual color pair" if idx == 0 else None,
        )
        ax2.plot([idx, idx], [mins[idx], maxs[idx]], color=NAVY, linewidth=1.6, zorder=4)
        ax2.scatter(
            [idx], [means[idx]], s=72, color=TEAL, edgecolors="white", linewidths=0.9, zorder=5,
            label="Mean forest fill" if idx == 0 else None,
        )
        label_y = 103.2
        ax2.text(
            idx, label_y, f"mean {means[idx]:.1f}%",
            ha="center", va="bottom", fontsize=7.9, fontweight="bold", color=NAVY,
        )

    ax2.axhline(
        100.0, color=AMBER, linestyle="--", linewidth=1.3, zorder=2,
        label="Forest ceiling: |E| = n_i + n_j - 1",
    )
    ax2.set_xticks(positions)
    ax2.set_xticklabels(
        [
            "Q_7\n(k=5, 10 pairs)",
            "Q_8\n(k=6, 15 pairs)",
            "Q_10\n(k=7, 21 pairs)",
            "Q_12\n(k=8, 28 pairs)",
        ],
        fontsize=8.3, color=NAVY, fontweight="bold",
    )
    ax2.set_ylabel("Pairwise forest edge saturation (%)", fontsize=9.2, fontweight="bold", color=NAVY)
    ax2.set_ylim(38, 112)
    ax2.set_title("B. Pairwise Forest Saturation (Four New Exact Witnesses)", fontsize=10.2, fontweight="bold", color=NAVY, pad=10)
    ax2.legend(loc="lower right", fontsize=7.6, frameon=True, facecolor="white", edgecolor="#CFD8DF")

    plt.tight_layout(pad=1.6)
    out = FIG_DIR / "q12_forest_matrix.png"
    fig.savefig(out, dpi=180)
    plt.close(fig)
    size = optimize_png(out, max_colors=96)
    print(f"Wrote {out} ({size} bytes)")
    return out


if __name__ == "__main__":
    make_bounds_overview()
    make_q12_forest_matrix()
