"""Draw the fourth block's three selection regions from holdout.py outputs."""

import csv

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D

data = np.load("plot_data.npz")
n, xy, log_mu, axes = (data[k] for k in ("indices", "coords", "log_mu", "axes"))
with open("tail_ids.csv", newline="") as stream:
    ranks = [r for r in csv.DictReader(stream) if r["block"] == "4"]
actual = np.isin(n, [int(r["actual"]) for r in ranks])
assert set(n[actual]) == set(n[log_mu.argsort()[:40]])

ink, hit, missed, extra = "#152e44", "#00695c", "#c34b16", "#365fbb"
plt.rcParams.update(
    {"font.family": "DejaVu Sans", "text.color": ink, "axes.labelcolor": ink}
)
fig, panels = plt.subplots(1, 3, figsize=(13, 4.55), sharey=True, sharex=True)
fig.subplots_adjust(top=0.76, bottom=0.20, left=0.055, right=0.985, wspace=0.09)
fig.text(
    0.055, 0.920, "Where do the lowest 40 viscosities fall?", weight="bold", size=18
)
fig.text(
    0.055,
    0.852,
    "Gram indices 750,001–1,000,000    /    Each line separates the 40 selected points from the rest of the cloud.",
    size=11,
)
style = [
    (hit, "o", 30, hit, "Selected and in the lowest 40"),
    (missed, "o", 30, "none", "Missed by the score"),
    (extra, "x", 26, extra, "Selected outside the lowest 40"),
]
xlim, ylim = (-0.85, 2.5), (2.15, 4.2)
methods = [
    ("PC1", "Principal axis"),
    ("absolute_imaginary", "Distance from the real axis"),
    ("OLS", "Fitted direction"),
]
for ax, u, (column, name) in zip(panels, axes.T, methods, strict=True):
    score = xy @ u
    order = score.argsort()
    cut = score[order[39:41]].mean()
    selected = score < cut
    assert set(n[selected]) == {int(r[column]) for r in ranks}
    visible = (
        (xy[:, 0] > xlim[0])
        & (xy[:, 0] < xlim[1])
        & (xy[:, 1] > ylim[0])
        & (xy[:, 1] < ylim[1])
    )
    assert visible[actual | selected].all()
    ax.set(
        xlim=xlim,
        ylim=ylim,
        aspect="equal",
        xticks=[-0.5, 0, 0.5, 1, 1.5, 2],
        yticks=[2.5, 3, 3.5, 4],
    )
    ax.set_facecolor("#f5f8fb")
    ax.spines[:].set_visible(False)
    ax.tick_params(colors="#536a7b", length=0, labelsize=9, pad=5)
    xx = np.array(xlim)
    yy = (cut - u[0] * xx) / u[1]
    ax.fill_between(xx, yy, ylim[1], color="#def3ed")
    ax.plot(xx, yy, "--", color="#477569", lw=1.1)
    ax.scatter(*xy[visible].T, c="#aabccc", s=2, linewidths=0, alpha=0.47)
    for mask, (color, marker, size, face, _) in zip(
        [actual & selected, actual & ~selected, selected & ~actual], style
    ):
        if marker == "x":
            ax.scatter(*xy[mask].T, s=size, marker=marker, color=color, linewidths=1.4)
        else:
            ax.scatter(
                *xy[mask].T,
                s=size,
                marker=marker,
                edgecolors=color,
                facecolors=face,
                linewidths=1.35,
            )
    ax.set_title(name, loc="left", weight="bold", size=11, pad=9)
    ax.set_title(
        f"{sum(actual & selected)}/40",
        loc="right",
        size=12,
        weight="bold",
        color=hit,
        pad=9,
    )
    ax.set_xlabel(r"$\mathrm{Re}\,E_1$", fontsize=10)
panels[0].set_ylabel(r"$|\mathrm{Im}\,E_1|$", fontsize=11)
handles = [
    Line2D(
        [],
        [],
        color=c,
        marker=m,
        markerfacecolor=f,
        markeredgewidth=1.5,
        ls="",
        label=label,
    )
    for c, m, _, f, label in style
]
fig.legend(
    handles=handles,
    loc="lower center",
    bbox_to_anchor=(0.5, 0.01),
    ncol=3,
    frameon=False,
    fontsize=10,
    handletextpad=0.3,
)
fig.savefig("lowest-40.png", dpi=155, facecolor="white")
