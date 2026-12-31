"""Equal-budget Gram retrieval. See BUDGET.md for design, outputs and limits."""
import argparse
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import csv
import ctypes as ct
from functools import lru_cache
from math import gcd, isqrt
from pathlib import Path
import subprocess
import tempfile

import numpy as np
from scipy.spatial import cKDTree

from clouds import gram, sums

HERE = Path(__file__).resolve().parent
R = 64
N, Q = 4096, 1024
STARTS = tuple(1_000_001 + i * 10_000 for i in range(16))
BUDGETS = (16, 32, 64, 128)
CONTROLS = ("matched", "sieved")
REPS = 31
GRIDS = [("prime", 0)] + [(k, r) for k in CONTROLS for r in range(1, REPS + 1)]
METRICS = ("candidate", "shortlist", "kemeny", "median", "mean", "layers", "buckets", "scanned")
FIELDS = ("start", "scale", "shifted", "grid", "rep", "budget", "queries", "scored") + METRICS


def stream(role, key):
    return np.random.Generator(np.random.PCG64([183068, role, key]))


def orbit(a, b):
    return sorted({(s*x, t*y) for x, y in ((a, b), (b, a))
                   for s in (-1, 1) for t in (-1, 1)})


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


@lru_cache(None)
def strata():
    bins = defaultdict(list)
    for a in range(R + 1):
        for b in range(a + 1):
            prime = is_prime(a*a + b*b) if b else a % 4 == 3 and is_prime(a)
            size = 1 if a == 0 else 4 if b in (0, a) else 8
            eligible = size == 8 and gcd(a, b) == 1 and (a+b) % 2 == 1
            bins[isqrt(a*a + b*b), size].append((a, b, prime, eligible))
    return bins


@lru_cache(None)
def anchors(kind, replicate):
    """Match whole orbits by integer radius and orbit size, allowing overlap."""
    if kind not in ("prime", *CONTROLS):
        raise ValueError(kind)
    rng = stream(11 if kind == "matched" else 12, replicate)
    points = []
    for (_, size), members in sorted(strata().items()):
        prime = [m for m in members if m[2]]
        if not prime:
            continue
        if kind == "prime" or (kind == "sieved" and size != 8):
            chosen = prime
        else:
            pool = members if kind == "matched" else [m for m in members if m[3]]
            chosen = [pool[i] for i in rng.choice(len(pool), size=len(prime), replace=False)]
        for a, b, _, _ in chosen:
            points.extend(orbit(a, b))
    return np.asarray(sorted(points), dtype=np.float64)


@lru_cache(None)
def kernel():
    with tempfile.TemporaryDirectory() as tmp:
        so = Path(tmp) / "score.so"
        subprocess.run(["g++", "-std=c++17", "-O3", "-ffp-contract=off", "-shared",
                        "-fPIC", str(HERE / "budget_kernel.cpp"), "-o", str(so)], check=True)
        fn = ct.CDLL(str(so)).score
    fn.argtypes = [ct.c_int] * 5 + [ct.c_void_p] * 10
    fn.restype = ct.c_int
    return fn


def nearest(tree, z, count):
    """Refuse ambiguous anchor, probe or truth distances, including cutoff ties."""
    k = min(count + 1, tree.n)
    dist, idx = tree.query(z, k=list(range(1, k + 1)))
    if np.any(np.diff(dist, axis=-1) == 0):
        raise ValueError("Exact distance tie in tree lookup")
    return np.ascontiguousarray(idx[..., :count], dtype=np.int32)


def index_grid(data, grid):
    idx = nearest(cKDTree(grid), data, 1).ravel()
    used, assignment = np.unique(idx, return_inverse=True)
    return cKDTree(grid[used]), np.ascontiguousarray(assignment, dtype=np.int32)


def evaluate(data, views, truth, grid, priority, budgets, trace=False, *, index=None, report=False):
    """Score nested prefixes and optionally return their full ordered ID trace."""
    data, views = (np.ascontiguousarray(x, dtype=np.float64) for x in (data, views))
    truth = np.ascontiguousarray(truth, dtype=np.int32)
    priority = np.ascontiguousarray(priority, dtype=np.uint64)
    budgets = np.ascontiguousarray(budgets, dtype=np.int32)
    n, q, j = len(data), len(views), len(budgets)
    if (data.shape != (n, 2) or views.shape != (q, 3, 2) or truth.shape != (q, 3)
            or priority.shape != (q, n) or budgets.shape != (j,) or not n or not q or not j
            or budgets[0] < 3 or budgets[-1] > n or np.any(np.diff(budgets) <= 0)):
        raise ValueError("Invalid dimensions or budgets")
    tree, assignment = index_grid(data, grid) if index is None else index
    if assignment.shape != (n,) or assignment.dtype != np.int32 or not assignment.flags.c_contiguous:
        raise ValueError("Invalid bucket assignment")
    out = np.empty((q, j, 7), np.int32)
    scans = np.empty((q, j), np.int32)
    ids = np.empty((q, budgets[-1]), np.int32) if trace else None
    # Double the probe horizon until every query fills. No dropping tail queries.
    limit = min(64, tree.n, int(budgets[-1]))
    while True:
        probes = nearest(tree, views, limit)
        arrays = (budgets, data, views, truth, assignment, probes, priority, out, ids, scans)
        status = kernel()(n, q, tree.n, limit, j, *(x.ctypes.data if x is not None else None
                                                   for x in arrays))
        if status == 0:
            break
        if status != 1 or limit == min(tree.n, budgets[-1]):
            raise RuntimeError(f"Candidate search failed with status {status}")
        limit = min(2 * limit, tree.n, int(budgets[-1]))
    if (np.any(scans < budgets) or np.any(scans > n) or np.any(out[..., 0] > 3)
            or np.any(out[..., 1] > out[..., 0]) or np.any(out[..., 2:5] > out[..., 1:2])
            or np.any(out < 0) or np.any(np.diff(out[..., 0], axis=1) < 0)):
        raise AssertionError("Retrieval invariants failed")
    if report:
        return out, ids, scans
    return out, ids


def inputs(start):
    _, z = sums(gram(np.arange(start, start + N + Q)))
    cloud = np.column_stack((z.real, z.imag))
    data, clean = cloud[:N], cloud[N:]
    truth = nearest(cKDTree(data), clean, 3)
    rng = stream(21, start)
    views = clean[:, None] + rng.normal(0, .04, size=(Q, 3, 2))
    shifted = views.copy()
    which = rng.integers(0, 3, Q)
    angle = rng.uniform(0, 2*np.pi, Q)
    shifted[np.arange(Q), which] += .35 * np.column_stack((np.cos(angle), np.sin(angle)))
    priority = stream(22, start).bit_generator.random_raw((Q, N))
    if max(np.abs(x).max() for x in (cloud, views, shifted)) * 8 >= R - 8:
        raise ValueError("Grid boundary margin too small")
    return data, (views, shifted), truth, priority


def block(start):
    data, pair, truth, priority = inputs(start)
    rows = []
    for scale in (4, 8):
        points = scale * data
        noisy = [scale * v for v in pair]
        for kind, rep in GRIDS:
            grid = anchors(kind, rep)
            index = index_grid(points, grid)
            for shifted, views in enumerate(noisy):
                scores, ids, scans = evaluate(points, views, truth, grid, priority, BUDGETS,
                                              trace=True, index=index, report=True)
                if (ids.min() < 0 or ids.max() >= N or
                        np.any(np.diff(np.sort(ids, axis=1), axis=1) == 0)):
                    raise AssertionError("Candidate budgets must contain distinct database IDs")
                totals = np.column_stack((scores.sum(axis=0), scans.sum(axis=0)))
                for b, counts in zip(BUDGETS, totals):
                    rows.append((start, scale, shifted, kind, rep, b, Q, Q*b, *counts))
    print(f"Completed block {start}", flush=True)
    return rows


def run(dest, jobs):
    kernel()
    for kind, rep in GRIDS:
        anchors(kind, rep)
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        blocks = list(pool.map(block, STARTS))
    dest.mkdir(parents=True, exist_ok=True)
    with (dest / "budget_counts.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(FIELDS)
        writer.writerows(row for rows in blocks for row in rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=4)
    args = parser.parse_args()
    run(args.out, args.jobs)
