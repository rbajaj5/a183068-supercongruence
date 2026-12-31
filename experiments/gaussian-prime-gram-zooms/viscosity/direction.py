"""Post hoc comparison. Freeze one tilted direction from the training data only.
Compare the first PC, coordinates, a fitted projection and both PCs with the same
height feature and nearest-neighbor estimator. PCA uses centered, unscaled coordinates.
"""

import csv

import numpy as np
from pilot import dataset
from scipy.spatial import cKDTree
from scipy.stats import spearmanr

n, t, x, y = dataset(np.load("local_work.npy"))
tr = n <= 250000
assert tr.sum() == 24269 and n[tr].max() < 250000
z = x - x[tr].mean(axis=0)
h = np.log(np.log(t / (2 * np.pi)))
h = h - h[tr].mean()
pc = np.linalg.eigh(np.cov(z[tr].T))[1][:, ::-1]
if np.corrcoef((z @ pc)[tr, 0], y[tr])[0, 1] < 0:
    pc[:, 0] *= -1
coef = np.linalg.lstsq(np.column_stack((np.ones(len(n)), h, z))[tr], y[tr], rcond=None)[
    0
]
axis = coef[2:] / np.linalg.norm(coef[2:])
print("OLS coefficients, intercept, centered height, Re, |Im|", coef)
print(
    "unit fitted direction",
    axis,
    "PC1",
    pc[:, 0],
    "angle (deg)",
    np.degrees(np.arccos(abs(axis @ pc[:, 0]))),
)
with open("direction.csv", "w", newline="") as out:
    w = csv.writer(out, lineterminator="\n")
    w.writerow(
        ["method", "k", "block", "log_mu_MAE", "rho_predictions", "rho_projection"]
    )
    for key, u in [
        ("PC1", z @ pc[:, 0]),
        ("Re", z[:, 0]),
        ("absIm", z[:, 1]),
        ("OLS_axis", z @ axis),
        ("plane", z @ pc),
    ]:
        f = np.column_stack((h, u))
        f = (f - f[tr].mean(axis=0)) / f[tr].std(axis=0)
        idx = cKDTree(f[tr]).query(f[~tr], k=301, workers=3)[1]
        for k in [101, 31, 301]:
            pred = np.median(y[tr][idx[:, :k]], axis=1)
            for j in [2, 3]:
                take = (n > (j - 1) * 250000) & (n <= j * 250000)
                ref = y[take]
                est = pred[take[~tr]]
                r = [
                    key,
                    k,
                    j,
                    np.abs(est - ref).mean(),
                    spearmanr(est, ref).statistic,
                    spearmanr(u[take], ref).statistic if u.ndim == 1 else "",
                ]
                w.writerow(r)
                if k == 101:
                    print(r, flush=True)
