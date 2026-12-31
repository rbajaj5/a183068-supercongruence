"""Average candidate recall over uniform within-layer orders, 4x shifted panel."""
import argparse
import csv
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist

from budget import BUDGETS, GRIDS, STARTS, anchors, inputs

FIELDS = ("start", "grid", "rep", "budget", "expected_hits", "guaranteed_hits", "possible_hits")


def expectation(data, views, truth, grid, budgets=BUDGETS):
    # Independent implementation: use dense distances to all anchors and all
    # occupied buckets. No C++ kernel and no priority keys enter the calculation.
    q = len(truth)
    idx = np.concatenate([cdist(part, grid, "sqeuclidean").argmin(axis=1)
                          for part in np.array_split(data, min(16, len(data)))])
    occupied, group, size = np.unique(idx, return_inverse=True, return_counts=True)
    m = len(occupied)
    dist = cdist(views.reshape(-1, 2), grid[occupied], "sqeuclidean").reshape(q, 3, m)
    arrival = dist.argsort(axis=2).argsort(axis=2).min(axis=1)
    # Layer membership counts and true-neighbor counts for each query.
    offset = np.arange(q)[:, None] * m
    key = arrival + offset
    count = np.bincount(key.ravel(), np.tile(size, q), minlength=q*m).reshape(q, m)
    hits = np.bincount(np.take_along_axis(key, group[truth], axis=1).ravel(),
                       minlength=q*m).reshape(q, m)
    earlier = count.cumsum(axis=1) - count
    for b in budgets:
        take = np.clip(b - earlier, 0, count)
        # Conditional uniform order in each layer gives a hypergeometric draw.
        expected = (hits * take / np.maximum(count, 1)).sum()
        low = np.maximum(hits + take - count, 0).sum()
        high = np.minimum(hits, take).sum()
        yield b, expected, int(low), int(high)


def run(directory):
    directory.mkdir(exist_ok=True, parents=True)
    rows = []
    for start in STARTS:
        data, (_, views), truth, _ = inputs(start)
        for kind, rep in GRIDS:
            for b, expected, low, high in expectation(4*data, 4*views, truth, anchors(kind, rep)):
                rows.append((start, kind, rep, b, f"{expected:.9f}", low, high))
        print(f"Integrated block {start}", flush=True)
    with (directory / "budget_expected.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(FIELDS)
        w.writerows(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    run(parser.parse_args().directory)
