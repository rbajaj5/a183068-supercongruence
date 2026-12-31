"""Independently replay the 4x contaminated Gaussian-prime trials and audit ties."""
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

import numpy as np
from scipy.spatial.distance import cdist

from clouds import gram, sums


def noise(seed):
    # Reproduce the uniform stream, then transform 14 draws per query.
    values = []
    state = seed + 201
    for _ in range(128 * 14):
        state = (1664525 * state + 1013904223) % 2**32
        values.append((state + 0.5) / 2**32)
    u = np.reshape(values, (128, 14))
    angle = 2 * np.pi * u[:, -1]
    z = np.sqrt(-2 * np.log(u[:, :12:2])) * np.cos(2 * np.pi * u[:, 1:12:2])
    delta = 0.04 * z.reshape(128, 3, 2)
    delta[np.arange(128), (3 * u[:, -2]).astype(int)] += 0.35 * np.c_[np.cos(angle), np.sin(angle)]
    return 4 * delta


def buckets(points):
    # Sieve the square directly, independently of the orbit construction.
    r = int(np.ceil(np.abs(points).max())) + 6
    prime = np.ones(2 * r**2 + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, int(np.sqrt(2 * r**2)) + 1):
        if prime[p]:
            prime[p*p::p] = False
    x, y = np.mgrid[-r:r+1, -r:r+1]
    axis = np.abs(x + y)
    mask = np.where(x * y != 0, prime[x*x + y*y], prime[axis] & (axis % 4 == 3))
    anchors = np.c_[x[mask], y[mask]]

    def assign(z):
        dist = cdist(z, anchors, 'sqeuclidean')
        if np.any((dist == dist.min(axis=1, keepdims=True)).sum(axis=1) != 1):
            raise ValueError("Anchor tie requires the JavaScript enumeration order")
        return dist.argmin(axis=1)

    return assign


def consensus(dist):
    # Place the first item and keep all minimizing orders on these small lists.
    # Order the solutions by their reverses to mirror JS's smallest-last rule.
    m = dist.shape[1]
    positions = dist.argsort(kind='stable').argsort()
    penalty = (positions[:, :, None] > positions[:, None, :]).sum(axis=0).tolist()
    best = {(): (0, [()])}
    for size in range(1, m + 1):
        for subset in combinations(range(m), size):
            options = []
            for i, a in enumerate(subset):
                rest = subset[:i] + subset[i+1:]
                cost, orders = best[rest]
                options.append((cost + sum(penalty[a][b] for b in rest), a, orders))
            low = min(cost for cost, _, _ in options)
            best[subset] = low, [(a,) + t for cost, a, tails in options if cost == low for t in tails]
    return sorted(best[tuple(range(m))][1], key=lambda p: p[::-1])


def replay(start, seed):
    _, z = sums(gram(np.arange(start, start + 640)))
    points = 4 * np.c_[z.real, z.imag]
    data, queries = points[:512], points[512:]
    views = queries[:, None, :] + noise(seed)
    assign = buckets(points)
    index = assign(data)
    probes = assign(views.reshape(-1, 2)).reshape(-1, 3)
    truth = cdist(queries, data, 'sqeuclidean').argsort(kind='stable')[:, :3]
    stats = Counter(N=len(queries), work=0, short=0, nonempty=0, unique=0)
    scores, ties = {}, Counter()
    for v, probe, target in zip(views, probes, truth):
        candidates = np.flatnonzero(np.isin(index, probe))
        d = cdist(v, data, 'sqeuclidean')
        short = np.unique(candidates[d[:, candidates].argsort(kind='stable')[:, :3]])
        orders = consensus(d[:, short])
        stats.update(work=len(candidates), short=len(short), nonempty=int(len(short) > 0),
                     unique=int(len(short) > 0 and len(orders) == 1))
        estimates = np.array([v[0], v.mean(axis=0), np.median(v, axis=0)])
        nearest = cdist(estimates, data[short], 'sqeuclidean').argsort(kind='stable')[:, :3]
        preds = dict(zip(('one', 'mean', 'median'), short[nearest]))
        # The clean-query top three within a pool recover exactly its
        # intersection with the global top three, also for undersized pools.
        preds.update(kemeny=short[list(orders[0][:3])], oracle=short, candidate=candidates)
        for name, pred in preds.items():
            h = len(set(pred).intersection(target))
            scores.setdefault(name, Counter(hits=0, pairs=0, all=0)).update(
                hits=h, pairs=h*(h-1)//2, all=int(h == 3))
        # Only score alternatives after all rankings are fixed.
        hits = [len(set(short[list(p[:3])]).intersection(target)) for p in orders]
        ties.update(low=min(hits), high=max(hits), variable=int(min(hits) != max(hits)))
    return dict(start=start, seed=seed, scale=4, mode='prime', contaminated=True,
                ans=scores, **stats), ties


def main():
    report = json.loads(Path(__file__).with_name('neighbors_results.json').read_text())
    expected = [x for x in report['conditions']
                if x['scale'] == 4 and x['mode'] == 'prime' and x['contaminated']]
    runs, bounds = zip(*(replay(s, k) for s, k in product((10001, 250001), (11, 31, 111, 311))))
    if list(runs) != expected:
        raise ValueError("4x contaminated trials differ from saved counts")
    summary = report['summary']['4,prime,true']
    n = sum(run['N'] for run in runs)
    for name in runs[0]['ans']:
        hits = sum(run['ans'][name]['hits'] for run in runs)
        for key, denominator in [('hits', 3*n), ('pairs', 3*n), ('all', n)]:
            total = sum(run['ans'][name][key] for run in runs)
            if total / denominator != summary['ans'][name][key] or n != summary['N']:
                raise ValueError(f"Aggregate mismatch for {name} {key}")
        print(f"{name:10} {hits}/{3*n} = {hits/(3*n):.4%}")
    totals = sum(bounds, Counter())
    print(f"Kemeny hits across all optimal tie choices: {totals['low']} to {totals['high']}"
          f" ({totals['variable']} trials with variable hits)")


if __name__ == '__main__':
    main()
