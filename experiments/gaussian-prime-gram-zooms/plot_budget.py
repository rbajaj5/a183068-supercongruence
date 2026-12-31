"""Plot only the shifted comparisons, with raw values in budget_summary.csv."""
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def plot(directory):
    with (directory / "budget_summary.csv").open(newline="") as f:
        rows = {(r["scale"], r["control"], r["metric"], int(r["budget"])): r
                for r in csv.DictReader(f) if r["shifted"] == "1"}
    ink, muted = "#132D42", "#4A6275"
    series = [("matched", "Shell and orbit size", "#096B9F", "o", -.055),
              ("sieved", "Stricter lattice control", "#B34412", "s", .055)]
    fig, axes = plt.subplots(2, 2, figsize=(11.5, 7.3), sharex=True, sharey="row")
    fig.subplots_adjust(left=.088, right=.973, top=.77, bottom=.15, hspace=.32, wspace=.12)
    fig.text(.06, .935, "How much does the prime grid gain at equal budgets?",
             fontsize=19, weight="bold", color=ink)
    fig.text(.06, .885, "One shifted view   /   Prime recall minus control mean, in percentage points",
             fontsize=12, color=muted)
    budgets = [16, 32, 64, 128]
    for i, (metric, title) in enumerate([("candidate", "Candidate recall"), ("kemeny", "Kemeny recall")]):
        for j, scale in enumerate(("4", "8")):
            ax = axes[i, j]
            ax.set_title(f"{scale}×   {title}@3", loc="left", fontsize=12, color=ink, weight="bold")
            ax.spines[:].set_visible(False)
            ax.grid(axis="y", color="#DDE6ED", lw=.8)
            ax.axhline(0, color=ink, lw=1.15)
            ax.tick_params(colors=muted, length=0, pad=6, labelsize=10)
            ax.set_xticks(range(4), budgets)
            ax.set_xlim(-.38, 3.38)
            ax.margins(y=.12)
            for key, label, color, marker, offset in series:
                values = [rows[scale, key, metric, b] for b in budgets]
                y, lo, hi = np.array([[float(v[x]) for v in values]
                                     for x in ("delta", "resample_lo", "resample_hi")])
                ax.errorbar(np.arange(4)+offset, y, yerr=np.array([y-lo, hi-y]), fmt=marker+"-",
                            lw=1.7, ms=6, color=color, capsize=3, elinewidth=1.15, label=label)
            if i == 1:
                ax.set_xlabel("Distinct candidates scored", color=muted, labelpad=7)
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, frameon=False, loc="upper left", ncol=2, bbox_to_anchor=(.05, .869),
               labelcolor=ink, fontsize=11)
    fig.text(.06, .034, "Bars span the central 95% of paired block and grid resamples. Above zero favors primes.",
             color=muted, fontsize=10)
    fig.savefig(directory / "budget_deltas.png", dpi=160, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    plot(parser.parse_args().directory)
