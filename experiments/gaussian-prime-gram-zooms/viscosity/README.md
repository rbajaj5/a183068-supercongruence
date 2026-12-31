# Which way should we read the Gram cloud?

[**Open the two-page PDF**](Gram-Cloud-Audit.pdf) · [Results](holdout.csv) · [Ranked Gram indices](tail_ids.csv) · [Reproduce the experiment](#reproduce-the-experiment)

On the last 250,000 Gram indices, we gave three scores the same task. Choose 40 of the 25,556 isolated bad Gram points and see how many of the 40 smallest viscosities they capture.

**The long axis of the folded cloud found 22 of 40.** Distance from the real axis found 7, and a fitted direction found 8. The fitted direction gave the strongest rank correlation across all 25,556 points.

![Three views of the same region of the fourth Gram cloud. PC1 recovers 22 of the 40 lowest viscosities, distance from the real axis 7, and the fitted direction 8.](lowest-40.png)

The green region in each panel contains the 40 points that score selects. Many low-viscosity points lie well to the right, below the horizontal cutoff in the middle panel. The sloping cut in the left panel catches more of them. All three selections and the true lowest 40 fit inside this crop. The [plotting code](plot.py) checks the selected indices against the saved lists.

## What did we reproduce?

This independent numerical study starts from [Yochay Jerby's paper](https://arxiv.org/abs/2610.21952), especially Figures 2, 5, 8–10 and 17. We solve $\theta(g_n)=n\pi$ and compute

$$
E_1(t) = \sum_{p\leq\lfloor\sqrt{t/(2\pi)}\rfloor}
\frac{e^{it\log p}}{\sqrt p},
\qquad \mu(g_n)=\left|\frac{Z'(g_n)}{Z(g_n)}\right|.
$$

The sum runs over ordinary primes. Fold the cloud across the real axis by taking $x=\operatorname{Re}E_1(g_n)$ and $y=|\operatorname{Im}E_1(g_n)|$. We restrict attention to isolated bad Gram points, where $(-1)^n Z(g_n)$ is negative and its two neighbors have positive parity-adjusted values. We require both neighbors to lie in the same block of 250,000 consecutive indices.

- In the first block, starting at index 1, we recovered **220,373 good points and 24,269 isolated bad points**. Index 250,000 qualifies only if we use the sign at 250,001.
- The five lowest viscosities occur at **8,569, 45,924, 64,256, 39,324 and 96,237**, in that order. See the [independent high-precision checks](confirmed.csv).

## Which scores work at later heights?

We estimated the directions on block 1 and used the same scores on each subsequent block. Each pair below gives the absolute Spearman correlation with viscosity over the full isolated sample, followed by the overlap of the two lowest-40 sets.

| Gram indices | Isolated bad | Principal axis | Negative distance | Fitted direction |
|---|---:|---:|---:|---:|
| 250,001–500,000 | 25,104 | 0.491 / **21** | 0.638 / 7 | **0.663** / 16 |
| 500,001–750,000 | 25,273 | 0.501 / **22** | 0.642 / 9 | **0.668** / 11 |
| 750,001–1,000,000 | 25,556 | 0.501 / **22** | 0.647 / 7 | **0.672** / 8 |

- **Principal axis (PC1)** uses the leading eigenvector of the centered, unscaled covariance of $(x,y)$. Only its sign uses viscosity, oriented toward increasing $\log\mu$. Its score is approximately $-0.9162x-0.4007y$.
- **Negative distance** uses $-y$. Taking the lowest scores selects the points farthest from the real axis.
- **Fitted direction** uses ordinary least squares for $\log\mu$ with an intercept, $\log\log(g_n/(2\pi))$, $x$ and $y$. We normalize the two spatial coefficients and use only their projection, approximately $-0.2093x-0.9778y$. It lies 54.3° from PC1. Centering shifts the scores by constants and preserves their ranks.

We explored directions on blocks 2 and 3, then checked the ordering of the three overall correlations on block 4. **The low-tail comparison is exploratory.** Figure 9 motivated the cutoff of 40. The [cutoff sweep](tail_counts.csv) shows how the gap changes. For instance, in block 4 at a cutoff of 1,000, PC1 and the fitted direction recover 568 and 564 points respectively. The rankings assume we already know which points are isolated and bad. They leave the proposed viscosity bound open.

### A separate prediction test

For each query, take the median log viscosity of the 101 nearest training points using standardized height and the indicated projected coordinates. In block 4, mean absolute error was 0.690 with PC1, 0.632 with distance, 0.615 with the fitted direction and 0.607 with both principal components. The raw rank comparisons above use no nearest-neighbor predictions.

[Initial models](pilot_scores.csv) · [25,000-index slices](pilot_subblocks.csv) · [Exploratory directions](direction.csv) · [Later blocks](holdout.csv)

## Reproduce the experiment

Run these commands from the root of a checkout of the `gaussian-prime-gram-zooms` branch with Python 3.12. The calculations need no network access after installation.

```sh
cd experiments/gaussian-prime-gram-zooms/viscosity
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python reproduce.py
```

The [runner](reproduce.py) uses a fresh temporary directory. It regenerates all ten CSVs and the plot, checks the selected indices, then compares the results with the committed tables. It leaves the checkout unchanged. The original two-page PDF accompanies the code. Page 1 covers viscosity and page 2 describes a separate [nearest-neighbor grid study](../BUDGET.md). The runner reproduces the numerical analysis on page 1 and the figure above.

- `python reproduce.py --check-only` recounts all 36 set intersections at cutoffs 10, 20 and 40 from the stored indices using only the standard library. Each column in [tail_ids.csv](tail_ids.csv) is sorted independently.
- `python reproduce.py --exact --out /tmp/gram-viscosity-run` keeps the new tables, figure and intermediate arrays in a new directory and requires byte-identical CSVs. The reference run used Linux, Python 3.12.16 and the [pinned dependencies](requirements.txt). By default counts and IDs match exactly, with relative tolerance $10^{-7}$ and absolute tolerance $10^{-8}$ for floating-point comparisons.

[Generation](pilot.py) uses a differentiated Riemann–Siegel expansion through $C_5$ with [coefficients from equations 7–12](https://mathworld.wolfram.com/Riemann-SiegelFormula.html). The [pilot](models.py) and [direction comparison](direction.py) use the first three blocks. [Independent checks](confirm.py) use 40 decimal digits. The [final calculation](holdout.py) extends the sample through index one million.

We recompute cases with $|Z|<10^{-5}$ at higher precision. The [early](checks.csv) and [late](holdout_precision.csv) spot checks record errors before replacement. At ranks 1, 40 and 41 of each block, the [12 comparisons to mpmath](edges.csv) differed by less than $5\times10^{-9}$ in viscosity. These checks do not certify every rank.
