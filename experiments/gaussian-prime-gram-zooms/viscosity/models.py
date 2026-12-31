"""Use cached Gram values from pilot.py. The primary test fixes k=101 and uses
standardized (height, PC1) vs. (height, PC1, PC2) for nearest-neighbour
median predictions of log viscosity. Other rows are sensitivity checks."""

import csv

import numpy as np
from pilot import dataset
from scipy.spatial import cKDTree
from scipy.stats import spearmanr

n, t, x, y = dataset(np.load("local_work.npy"))
tr = n <= 250000
mean = x[tr].mean(axis=0)
pcs = np.linalg.eigh(np.cov(x[tr].T))[1][:, ::-1]
pc = (x - mean) @ pcs
if np.corrcoef(pc[tr, 0], y[tr])[0, 1] < 0:
    pc[:, 0] *= -1
    pcs[:, 0] *= -1
height = np.log(np.log(t / (2 * np.pi)))
X = np.column_stack((height, pc))
X = (X - X[tr].mean(axis=0)) / X[tr].std(axis=0)
print("Folded principal direction", pcs[:, 0])
for b in range(1, 4):
    ix = (n > 250000 * (b - 1)) & (n <= 250000 * b)
    print(
        "Block",
        b,
        "Spearman of train-oriented PC1 with viscosity",
        spearmanr(pc[ix, 0], y[ix]).statistic,
    )
results = []
wt = []
for method, projection, offset in [
    ("height_pc1", X[:, :2], np.zeros_like(height)),
    ("height_pc1_pc2", X, np.zeros_like(height)),
    ("normalized_pc1", pc[:, :1], height),
    ("normalized_plane", pc, height),
    ("pc1", pc[:, :1], np.zeros_like(height)),
    ("plane", pc, np.zeros_like(height)),
]:
    target = y[tr] - offset[tr]
    tree = cKDTree(projection[tr])
    nei = tree.query(projection[~tr], k=301)[1]
    for k in [101, 31, 301]:
        yp = np.median(target[nei[:, :k]], axis=1) + offset[~tr]
        errors = abs(y[~tr] - yp)
        if method == "height_pc1" and k == 101:
            ref = errors
        for b in (2, 3):
            ix = (n[~tr] > 250000 * (b - 1)) & (n[~tr] <= 250000 * b)
            score = [
                method,
                k,
                b,
                int(ix.sum()),
                errors[ix].mean(),
                spearmanr(yp[ix], y[~tr][ix]).statistic,
            ]
            results.append(score)
            if k == 101:
                print(*score)
            if method == "height_pc1_pc2" and k == 101:
                for j in range(10):
                    inside = ix & (((n[~tr] - 1) // 25000) % 10 == j)
                    wt.append(
                        [
                            b,
                            j + 1,
                            int(inside.sum()),
                            ref[inside].mean(),
                            errors[inside].mean(),
                        ]
                    )
with open("pilot_scores.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerow(
        ["method", "k", "block", "isolated_bad", "log_mu_MAE", "Spearman_rho"]
    )
    writer.writerows(results)
with open("pilot_subblocks.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerow(
        ["block", "slice", "isolated_bad", "height_pc1_MAE", "height_pc1_pc2_MAE"]
    )
    writer.writerows(wt)
