"""Check the grids, occupied-anchor search and all scores and scan counts independently."""
from collections import Counter
from itertools import permutations
from math import gcd, isqrt

import numpy as np
from numpy.testing import assert_array_equal
from scipy.spatial.distance import cdist

import budget
from budget_expected import expectation
from clouds import gram, sums
from verify_neighbors import consensus


def reference(data, views, truth, grid, priority, budgets):
    """Use dense distances and sort every ID by its earliest anchor rank."""
    dist = cdist(data, grid, "sqeuclidean")
    assert np.all((dist == dist.min(axis=1, keepdims=True)).sum(axis=1) == 1)
    occupied, assignment = np.unique(dist.argmin(axis=1), return_inverse=True)
    scores, traces = [], []
    for v, target, tie_key in zip(views, truth, priority):
        d = cdist(v, grid[occupied], "sqeuclidean")
        assert np.all(np.diff(np.sort(d, axis=1), axis=1) > 0)
        arrival = d.argsort().argsort().min(axis=0) + 1
        order = np.lexsort((np.arange(len(data)), tie_key, arrival[assignment]))
        traces.append(order[:max(budgets)])
        rows = []
        for b in budgets:
            layer = arrival[assignment[order[b - 1]]]
            # Stable distance sorts on ascending IDs reproduce the ID tie rule.
            ids = np.sort(order[:b])
            dv = cdist(v, data[ids], "sqeuclidean")
            short = np.unique(ids[dv.argsort(kind="stable")[:, :3]])
            ranks = consensus(cdist(v, data[short], "sqeuclidean"))
            kemeny = short[list(ranks[0][:3])]
            centers = np.stack([np.median(v, axis=0), v.mean(axis=0)])
            dm = cdist(centers, data[short], "sqeuclidean")
            median, mean = short[dm.argsort(kind="stable")[:, :3]]
            hits = [len(set(target).intersection(s)) for s in (ids, short, kemeny, median, mean)]
            rows.append([*hits, layer, np.count_nonzero(arrival <= layer),
                         np.count_nonzero(arrival[assignment] <= layer)])
        scores.append(rows)
    scores = np.array(scores)
    return scores[:, :, :7], np.array(traces), scores[:, :, 7]


def check(data, queries, views, grid, priority, budgets):
    truth = cdist(queries, data, "sqeuclidean").argsort(kind="stable")[:, :3].astype(np.int32)
    args = data, views, truth, grid, priority
    expected, order, work = reference(*args, budgets)
    observed, trace, scans = budget.evaluate(*args, budgets, trace=True, report=True)
    assert_array_equal(scans, work)
    assert_array_equal(trace, order)
    assert_array_equal(observed, expected)
    for j, b in enumerate(budgets):
        single, prefix, scanned = budget.evaluate(*args, [b], trace=True, report=True)
        assert_array_equal(scanned[:, 0], work[:, j])
        assert_array_equal(prefix, order[:, :b])
        assert_array_equal(single[:, 0], expected[:, j])
    # Changing the answer key cannot affect routing.
    other = np.ascontiguousarray((truth + 1) % len(data))
    _, hidden = budget.evaluate(data, views, other, grid, priority, budgets, trace=True)
    assert_array_equal(hidden, order)


def test_routing():
    # The three optimal orders end in 0, 1 or 2. Only dropping ID 0 scores 3.
    data = np.array([[5, -4], [-5, -1], [-5, 5], [1, 3]], dtype=float)
    views = np.array([[[3, 7], [-8, -2], [3, -6]]], dtype=float)
    check(data, np.array([[0., 1.]]), views, np.zeros((1, 2)), np.zeros((1, 4), np.uint64), [3, 4])

    rng = np.random.default_rng(183068)
    for n, size in [(9, 1), (40, 151), (64, 16)]:
        data = rng.normal(size=(n, 2))
        data[1] = data[0]  # Two distinct IDs at equal distance in every view.
        queries = rng.normal(size=(13, 2))
        views = queries[:, None] + rng.normal(size=(13, 3, 2))
        grid = rng.normal(size=(size, 2))
        keys = rng.integers(0, 7, size=(13, n), dtype=np.uint64)  # frequent priority ties
        check(data, queries, views, grid, keys, [3, 5, 8, n])

    _, z = sums(gram(np.arange(900001, 900001 + 268)))
    points = 4 * np.column_stack((z.real, z.imag))
    data, queries = points[:256], points[256:]
    views = queries[:, None] + rng.normal(scale=0.16, size=(12, 3, 2))
    views[:, 1, 0] += 1.4
    keys = rng.bit_generator.random_raw((12, 256))
    for kind, rep in [("prime", 0), ("matched", 1), ("sieved", 1)]:
        check(data, queries, views, budget.anchors(kind, rep), keys, [16, 32, 64, 128])


def test_grids():
    def prime(n):
        return n > 1 and all(n % p for p in range(2, isqrt(n) + 1))

    def special(x, y):
        return x*y == 0 or abs(x) == abs(y)

    def strata(sites):
        return Counter((isqrt(x*x + y*y), 4 if special(x, y) else 8) for x, y in sites)

    axis = range(-budget.R, budget.R + 1)
    expected = {(x, y) for x in axis for y in axis
                if (prime(x*x + y*y) if x*y else abs(x+y) % 4 == 3 and prime(abs(x+y)))}
    fixed = {p for p in expected if special(*p)}
    counts = strata(expected)
    for kind in ("prime", "matched", "sieved"):
        for rep in ([0] if kind == "prime" else range(1, 32)):
            grid = budget.anchors(kind, rep)
            assert_array_equal(grid, grid.astype(int))
            sites = set(map(tuple, grid.astype(int).tolist()))
            assert len(sites) == len(grid) and (0, 0) not in sites
            assert strata(sites) == counts
            for x, y in sites:
                assert x in axis and y in axis
                assert (-x, y) in sites and (y, x) in sites  # generators of D4
            if kind == "prime":
                assert sites == expected
            if kind == "sieved":
                assert {p for p in sites if special(*p)} == fixed
                assert all(gcd(x, y) == 1 and (x+y) % 2 == 1 for x, y in sites - fixed)


def test_expectation():
    # Exhaust all within-layer priorities on a small two-layer example.
    data = np.array([[0., .1], [.1, 0.], [2., .1], [2., -.1], [1.9, 0.], [2.1, 0.]])
    grid = np.array([[0., 0.], [2., 0.]])
    views = np.array([[[.1, .1], [.3, -.1], [.4, .2]]])
    truth = np.array([[0, 2, 4]], dtype=np.int32)
    budgets = (3, 4, 5, 6)
    stats = list(expectation(data, views, truth, grid, budgets))
    keys = np.array(list(permutations(range(6))), dtype=np.uint64)
    out, _ = budget.evaluate(data, np.repeat(views, len(keys), axis=0),
                             np.repeat(truth, len(keys), axis=0), grid, keys, budgets)
    hits = out[:, :, 0]
    np.testing.assert_allclose(np.array(stats)[:, 1], hits.mean(axis=0))
    assert_array_equal(np.array(stats)[:, 2], hits.min(axis=0))
    assert_array_equal(np.array(stats)[:, 3], hits.max(axis=0))


if __name__ == "__main__":
    test_grids()
    test_routing()
    test_expectation()
    print("Grid checks, candidate prefixes, reference scores, scans and expectations agree.")
