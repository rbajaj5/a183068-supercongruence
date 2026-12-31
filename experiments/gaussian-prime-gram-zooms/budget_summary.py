"""Validate the complete design and summarize paired block-by-grid contrasts."""
import argparse
import csv
from itertools import product
from pathlib import Path

import numpy as np

from budget import BUDGETS, CONTROLS, FIELDS, GRIDS, METRICS, Q, N, REPS, STARTS, stream

CONDITIONS = list(product((4, 8), (0, 1), BUDGETS))
DRAWS = 20000


def read_counts(path):
    records = {}
    with path.open(newline="") as f:
        reader = csv.DictReader(f)
        if tuple(reader.fieldnames) != FIELDS:
            raise ValueError("Unexpected counts header")
        for row in reader:
            kind = row.pop("grid")
            v = {k: int(value) for k, value in row.items()}
            start, scale, shift, rep, b = (v[x] for x in ("start", "scale", "shifted", "rep", "budget"))
            key = (scale, shift, b, start, kind, rep)
            if key in records or v["queries"] != Q or v["scored"] != b * Q:
                raise ValueError(f"Duplicate record or wrong exposure at {key}")
            if (not 0 <= v["shortlist"] <= v["candidate"] <= 3*Q or
                    any(not 0 <= v[m] <= v["shortlist"] for m in METRICS[2:5]) or
                    not Q <= v["layers"] <= v["buckets"] <= 3*v["layers"] or
                    not b*Q <= v["scanned"] <= N*Q):
                raise ValueError(f"Inconsistent hit or work count at {key}")
            records[key] = [v[m] for m in METRICS]
    expected = {(*c, start, *grid) for c, start, grid in product(CONDITIONS, STARTS, GRIDS)}
    if set(records) != expected:
        raise ValueError("Design incomplete or unexpected rows")
    cube = np.array([[[records[(*c, s, *g)] for g in GRIDS] for s in STARTS] for c in CONDITIONS])
    nested = cube.reshape(2, 2, len(BUDGETS), len(STARTS), len(GRIDS), len(METRICS))
    for i in (0, 5, 6, 7):
        if np.any(np.diff(nested[..., i], axis=2) < 0):
            raise ValueError(f"Non-monotone {METRICS[i]}")
    return cube


def read_expected(path, cube):
    """Check the independent finite-population bounds on every 4x shifted run."""
    hit = np.full((len(BUDGETS), len(STARTS), len(GRIDS)), np.nan)
    with path.open(newline="") as f:
        for row in csv.DictReader(f):
            b, s = int(row["budget"]), int(row["start"])
            i, j, k = BUDGETS.index(b), STARTS.index(s), GRIDS.index((row["grid"], int(row["rep"])))
            observed = cube[CONDITIONS.index((4, 1, b)), j, k, 0]
            lo, hi = int(row["guaranteed_hits"]), int(row["possible_hits"])
            value = float(row["expected_hits"])
            if (np.isfinite(hit[i, j, k]) or not 0 <= lo <= observed <= hi <= 3*Q
                    or not lo <= value <= hi):
                raise ValueError("Invalid layer bounds or repeated record")
            hit[i, j, k] = value
    if not np.isfinite(hit).all():
        raise ValueError("Missing layer expectation")
    return hit


def weights(n, role):
    # Same sampled grid panel across all blocks. Reuse weights across endpoints.
    return stream(role, 0).multinomial(n, np.full(n, 1/n), size=DRAWS) / n


def summarize(cube, expected, output):
    # Axes in cube are condition, block, grid and metric.
    units = np.array([100 / (3*Q)] * 5 + [1 / Q] * 3)
    block_w = weights(len(STARTS), 31)
    grid_w = weights(REPS, 32)
    # A crossed resample, not a resample of independent query-grid pairs.
    joint = (block_w[:, :, None] * grid_w[:, None, :]).reshape(DRAWS, -1)
    # Append only the integrated 4x shifted cells. Reuse the same paired weights.
    labels = [(condition, name) for condition in CONDITIONS for name in METRICS]
    labels += [((4, 1, b), "expected_candidate") for b in BUDGETS]
    scale = np.r_[np.tile(units, len(CONDITIONS)), np.full(len(BUDGETS), 100 / (3*Q))]
    raw = cube.transpose(0, 3, 1, 2).reshape(-1, len(STARTS), len(GRIDS))
    panel = np.concatenate((raw, expected), axis=0)
    prime = panel[:, :, 0]
    with output.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("scale", "shifted", "budget", "control", "metric", "unit",
                         "prime", "control_mean", "delta", "resample_lo", "resample_hi",
                         "control_min", "control_max", "blocks_prime_higher",
                         "blocks_equal", "grids_prime_higher", "grids_equal"))
        for kind in CONTROLS:
            ix = [i for i, g in enumerate(GRIDS) if g[0] == kind]
            control = panel[:, :, ix]
            diff = prime[:, :, None] - control
            samples = joint @ diff.reshape(len(labels), -1).T
            bounds = np.quantile(samples, [0.025, 0.975], axis=0) * scale
            for i, (condition, metric) in enumerate(labels):
                p = prime[i].mean() * scale[i]
                grids = control[i].mean(axis=0) * scale[i]
                numbers = [p, grids.mean(), p - grids.mean(), *bounds[:, i],
                           grids.min(), grids.max()]
                blocks_delta = diff[i].sum(axis=1)
                grids_delta = diff[i].sum(axis=0)
                counts = [n for a in (blocks_delta, grids_delta)
                          for n in ((a > 0).sum(), (a == 0).sum())]
                unit = "per_query" if metric in ("layers", "buckets", "scanned") else "percent"
                writer.writerow((*condition, kind, metric, unit,
                                 *(f"{v:.6f}" for v in numbers), *counts))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    cube = read_counts(root / "budget_counts.csv")
    expected = read_expected(root / "budget_expected.csv", cube)
    summarize(cube, expected, root / "budget_summary.csv")
