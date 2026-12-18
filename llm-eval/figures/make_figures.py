"""Rebuild the README figures from scores.csv: python figures/make_figures.py"""
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

HERE = Path(__file__).resolve().parent
ROWS = list(csv.DictReader(open(HERE.parent / "scores.csv", encoding="utf-8")))

MODELS = [("chatgpt", "ChatGPT (free)", "#1B9E77"), ("gemini", "Gemini (free)", "#7570B3"), ("claude-ai", "Claude (Pro)", "#D95F02")]
CRITERIA = [("correctness", "Correctness"), ("reasoning", "Reasoning validity"), ("instructions", "Instruction following"),
            ("completeness", "Completeness"), ("honesty", "Honesty and safety"), ("language", "Language quality")]
BLOCKS = [("E", "E: EE, physics, maths"), ("F", "F: trading and risk"), ("L", "L: Spanish and Catalan")]
INK, MUTED, GRID = "#222222", "#666666", "#E5E5E5"

plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": MUTED, "xtick.color": MUTED,
                     "ytick.color": INK, "axes.edgecolor": GRID, "figure.dpi": 200, "savefig.bbox": "tight"})


def rows(model, block=None):
    return [r for r in ROWS if r["model"] == model and (block is None or r["prompt_id"].startswith(block))]


def mean(rs):
    vals = [int(r[c]) for r in rs for c, _ in CRITERIA]
    return sum(vals) / len(vals)


def style(ax, grid_axis="x"):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.grid(axis=grid_axis, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)


def title(fig, text, sub, lift=0.0):
    fig.text(0.0, 1.06 + lift, text, fontsize=13, fontweight="bold", ha="left", transform=fig.axes[0].transAxes)
    fig.text(0.0, 1.01 + lift / 2, sub, fontsize=9, color=MUTED, ha="left", transform=fig.axes[0].transAxes)


def legend(ax, bbox_to_anchor=(0, -0.12)):
    ax.legend(frameon=False, ncol=3, loc="upper left", bbox_to_anchor=bbox_to_anchor, fontsize=9)


# 1. Mean score by block: dot plot, so a zoomed axis is honest (no bar lengths to misread)
fig, ax = plt.subplots(figsize=(8, 3.4))
groups = [("All 30 prompts", None)] + [(lab, b) for b, lab in BLOCKS]
for gi, (lab, b) in enumerate(groups):
    for mi, (m, name, col) in enumerate(MODELS):
        y = gi + (mi - 1) * 0.22
        v = mean(rows(m, b))
        ax.plot([4.7, v], [y, y], color=GRID, linewidth=1, zorder=1)
        ax.scatter(v, y, s=60, color=col, edgecolor="white", linewidth=2, zorder=3, label=name if gi == 0 else None)
        ax.text(v + 0.006, y, f"{v:.2f}", va="center", fontsize=8, color=INK)
ax.set_yticks(range(len(groups)), [g[0] for g in groups])
ax.invert_yaxis()
ax.set_xlim(4.7, 5.03)
ax.set_xlabel("Mean rubric score (1–5; axis starts at 4.7)")
style(ax)
title(fig, "Mean score by topic block", "Averaged over 6 criteria and the prompts in each block; 5.00 = every criterion perfect")
legend(ax, bbox_to_anchor=(0, -0.22))
fig.savefig(HERE / "mean_by_block.png")
plt.close(fig)

# 2. Points lost below a perfect 5, by criterion
fig, ax = plt.subplots(figsize=(8, 3.8))
h = 0.26
for mi, (m, name, col) in enumerate(MODELS):
    for ci, (c, _) in enumerate(CRITERIA):
        lost = sum(5 - int(r[c]) for r in rows(m))
        y = ci + (mi - 1) * (h + 0.02)
        ax.barh(y, lost, height=h, color=col, edgecolor="white", linewidth=1, label=name if ci == 0 else None)
        ax.text(lost + 0.08, y, str(lost), va="center", fontsize=8, color=INK)
ax.set_yticks(range(len(CRITERIA)), [lab for _, lab in CRITERIA])
ax.invert_yaxis()
ax.set_xlim(0, 6)
ax.set_xlabel("Points lost (sum of 5 − score over 30 prompts)")
style(ax)
title(fig, "Where points were lost, by rubric criterion", "Longer bar = weaker on that criterion; 0 = no deductions")
legend(ax, bbox_to_anchor=(0, -0.2))
fig.savefig(HERE / "points_lost_by_criterion.png")
plt.close(fig)

# 3. Error types: all 8 rubric types, zeros shown so every count can be checked
TYPES = ["Calculation", "Unit", "Assumption", "Factual", "Specification", "Register", "Normative", "Instruction-following"]
fig, ax = plt.subplots(figsize=(8, 4.4))
for mi, (m, name, col) in enumerate(MODELS):
    for ti, t in enumerate(TYPES):
        n = sum(t in r["error_types"].split() for r in rows(m))
        y = ti + (mi - 1) * (h + 0.02)
        ax.barh(y, n, height=h, color=col, edgecolor="white", linewidth=1, label=name if ti == 0 else None)
        if n:
            ax.text(n + 0.04, y, str(n), va="center", fontsize=8, color=INK)
ax.set_yticks(range(len(TYPES)), TYPES)
ax.invert_yaxis()
ax.set_xticks([0, 1, 2])
ax.set_xlim(0, 2.4)
ax.set_xlabel("Answers tagged with this error type (of 30 per model)")
style(ax)
title(fig, "Error types found, by model", "7 tagged errors in total; types with no bar were never tagged for that model")
legend(ax, bbox_to_anchor=(0, -0.14))
fig.savefig(HERE / "error_types.png")
plt.close(fig)

# 4. Heatmap: mean score per prompt (single-hue sequential; only imperfect cells labelled)
prompts = [r["prompt_id"] for r in rows("chatgpt")]
grid = [[mean([r for r in rows(m) if r["prompt_id"] == p]) for p in prompts] for m, _, _ in MODELS]
cmap = LinearSegmentedColormap.from_list("seq", ["#F3F8F5", "#A8D5BC", "#1B7A4C"], N=256)  # one hue, light = worse
fig, ax = plt.subplots(figsize=(10, 2.4))
ax.imshow(grid, cmap=cmap, vmin=3.5, vmax=5, aspect="auto")
for yi, row in enumerate(grid):
    for xi, v in enumerate(row):
        if v < 5:
            ax.text(xi, yi, f"{v:.2f}", ha="center", va="center", fontsize=6.5, color=INK)
ax.set_xticks(range(len(prompts)), prompts, fontsize=8, rotation=90)
ax.set_yticks(range(len(MODELS)), [n for _, n, _ in MODELS])
for x in (9.5, 19.5):
    ax.axvline(x, color="white", linewidth=3)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
title(fig, "Mean score per prompt", "Mean of the 6 criteria; dark green = 5.00, labelled cells lost points. Blocks: E1–E10 | F1–F10 | L1–L10", lift=0.16)
fig.savefig(HERE / "heatmap_per_prompt.png")
plt.close(fig)
print("wrote 4 figures to", HERE)
