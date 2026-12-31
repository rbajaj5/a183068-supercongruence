"""Post-selection check. Compare the frozen projections on indices 750001 to 1000000.
We test the order |rho(OLS)| > |rho(absIm)| > |rho(PC1)| noticed at lower heights.
Use the first block's axes for prediction. Refit an unsupervised PC1 locally as a diagnostic.
"""

import csv

import mpmath as mp
import numpy as np
from pilot import generate
from scipy.spatial import cKDTree
from scipy.stats import spearmanr


def block(D, b):
    data = D[250000 * (b - 1) + 1 : 250000 * b + 1]
    n, t, re, im, z, zp = data.T
    assert np.all(z != 0)
    good = (1 - 2 * (n % 2)) * z > 0
    ids = np.flatnonzero(good[:-2] & ~good[1:-1] & good[2:]) + 1
    X = np.column_stack([re[ids], abs(im[ids])])
    Y = np.log(abs(zp[ids] / z[ids]))
    h = np.log(np.log(t[ids] / (2 * np.pi)))
    return n[ids].astype(int), X, Y, h


a = np.load("local_work.npy")
d = generate(1000000)
assert np.max(abs(d[: len(a), 2:4] - a[:, 2:4])) < 2e-8
tail = d[750001:1000001]
test = np.unique(
    np.r_[
        0,
        249999,
        np.argsort(abs(tail[:, 4]))[:8],
        np.flatnonzero(abs(tail[:, 4]) < 1e-5),
        np.random.default_rng(2806).integers(0, len(tail), size=8),
    ]
)
with open("holdout_precision.csv", "w", newline="") as out, mp.workdps(32):
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["n", "Z_abs_error", "Zprime_abs_error", "replaced"])
    for j in test:
        t = mp.grampoint(int(tail[j, 0]))
        z = float(mp.siegelz(t))
        zd = float(mp.siegelz(t, derivative=1))
        assert np.sign(z) == np.sign(tail[j, 4])
        small = abs(tail[j, 4]) < 1e-5
        w.writerow(
            [int(tail[j, 0]), abs(z - tail[j, 4]), abs(zd - tail[j, 5]), int(small)]
        )
        if small:
            tail[j, 4:6] = z, zd
n, x, y, h = block(a, 1)
assert len(y) == 24269
center = x.mean(0)
x -= center
p = np.linalg.eigh(np.cov(x.T))[1][:, ::-1]
if np.corrcoef(x @ p[:, 0], y)[0, 1] < 0:
    p[:, 0] *= -1
beta = np.linalg.lstsq(np.column_stack([np.ones(len(y)), h, x]), y, rcond=None)[0][-2:]
beta = beta / np.linalg.norm(beta)


def fit(u, xt, ht):
    f = np.column_stack((h, x @ u))
    t = np.column_stack((ht, xt @ u))
    ids = cKDTree(f / f.std(0)).query(t / f.std(0), k=101, workers=3)[1]
    return np.median(y[ids], axis=1)


with open("holdout.csv", "w", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(
        [
            "block",
            "n",
            "method",
            "abs_rho_raw",
            "log_mu_MAE",
            "rho_predictions",
            "n_in_lowest40_raw",
        ]
    )
    for b in [2, 3, 4]:
        ni, xi, yi, hi = block(a if b < 4 else d, b)
        xi -= center
        local = np.linalg.eigh(np.cov(xi.T))[1][:, -1]
        if local @ p[:, 0] < 0:
            local *= -1
        for name, u in [
            ("PC1", p[:, 0]),
            ("absolute_imaginary", np.array([0, -1])),
            ("OLS", beta),
            ("localPC1", local),
            ("both", p),
        ]:
            mae = rho = raw = hits = ""
            if name != "localPC1":
                pred = fit(u, xi, hi)
                mae = np.abs(pred - yi).mean()
                rho = spearmanr(pred, yi).statistic
            if name != "both":
                raw = abs(spearmanr(xi @ u, yi).statistic)
                hits = len(set(np.argsort(yi)[:40]) & set(np.argsort(xi @ u)[:40]))
            row = [b, len(yi), name, raw, mae, rho, hits]
            print(*row, flush=True)
            w.writerow(row)

# Sensitivity analysis for the tail diagnostic. Lower scores select lower viscosity.
with (
    open("tail_counts.csv", "w", newline="") as f,
    open("tail_ids.csv", "w", newline="") as g,
    open("edges.csv", "w", newline="") as z,
):
    wc = csv.writer(f, lineterminator="\n")
    wi = csv.writer(g, lineterminator="\n")
    we = csv.writer(z, lineterminator="\n")
    wc.writerow(["block", "k", "PC1", "absolute_imaginary", "OLS"])
    wi.writerow(["block", "rank", "actual", "PC1", "absolute_imaginary", "OLS"])
    we.writerow(["block", "rank", "n", "mu", "mu_mpmath", "abs_error"])
    for b in [1, 2, 3, 4]:
        ni, xi, yi, hi = block(a if b < 4 else d, b)
        U = np.column_stack((p[:, 0], [0.0, -1.0], beta))
        if b == 4:
            np.savez("plot_data.npz", indices=ni, coords=xi, log_mu=yi, axes=U)
        rank = np.column_stack((yi, (xi - center) @ U)).argsort(axis=0)
        for k in [10, 20, 40, 80, 100, 200, 400, 1000]:
            true = set(rank[:k, 0])
            wc.writerow(
                [b, k, *[len(true.intersection(rank[:k, j])) for j in [1, 2, 3]]]
            )
        for j in range(40):
            wi.writerow([b, j + 1, *ni[rank[j]]])
        if b == 1:
            assert list(ni[rank[:5, 0]]) == [8569, 45924, 64256, 39324, 96237]
        with mp.workdps(35):
            for j in [0, 39, 40]:
                ix = rank[j, 0]
                t0 = mp.grampoint(int(ni[ix]))
                mu = abs(mp.siegelz(t0, derivative=1) / mp.siegelz(t0))
                diff = float(abs(np.exp(yi[ix]) - mu))
                we.writerow([b, j + 1, ni[ix], np.exp(yi[ix]), mp.nstr(mu, 24), diff])
                assert diff < 1e-6
