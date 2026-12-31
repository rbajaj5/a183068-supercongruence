# Nearest neighbors from three noisy views of a Gram cloud

**Exploratory retrieval experiment.** At 4× with Gaussian-prime anchors and one shifted view, exact Kemeny aggregation recovered **2,001 of 3,072** true neighbors (65.1%). The arithmetic mean recovered 1,691 (55.0%) and the coordinate median recovered 2,013 (65.5%). Kemeny gained 310 hits over the mean and trailed the median by 12. The 4× multiplier scales the cloud relative to the lattice. It does not multiply the contamination.

[Experiment](neighbors.js) · [Counts and summaries](neighbors_results.json) · [Independent check](verify_neighbors.py) · [Parent cloud experiment](README.md)

## Reproduce

From the repository root, run the following commands. The JavaScript program uses only Node.js built-ins. The optional Python check imports the existing [clouds.py](clouds.py). Versions used here were Node.js 24.24.0, Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0.

```sh
cd experiments/gaussian-prime-gram-zooms
node neighbors.js --test
node neighbors.js --check
python3 verify_neighbors.py
```

The first command after changing directories checks the Kemeny cost, multiplicity and selected order against all permutations for 150 small fixtures (1–5 items), plus edge cases. The second reruns the experiment, checks matched grid counts and compares all 64 records and eight summaries to the saved JSON. To capture a separate run, use `node neighbors.js > replay.json`. Floating-point differences near a cell or distance boundary could affect a replay.

The independent Python check uses the repository's log-gamma Gram solver, sieves lattice points directly and builds optimal orders **first item first**. It checks every raw field for the eight 4× contaminated prime conditions and recomputes the aggregate recalls. The Node run also agrees on every JSON value with the original pilot from `Gaussian-Prime-Neighbors.zip` (archive SHA-256 `4f932fa703bb2026985d0e34e821abb77c52bc71da676c92d2b0b2da31bc3c1a`). The archive is unnecessary for reproduction.

## Recall@3

All retrieval columns are percentages. The final two columns give mean numbers of distinct candidates and shortlisted IDs per trial. Both oracle columns use the clean query and give upper bounds within the specified pools.

| Scale | Grid | Shifted views | View 1 | Mean | Median | Kemeny | Shortlist oracle | Candidate oracle | Candidates | Shortlist |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4× | Prime | 0 | 63.44 | 67.45 | 66.73 | 66.83 | 72.01 | 73.31 | 9.31 | 3.57 |
| 4× | Prime | 1 | 48.67 | 55.05 | 65.53 | 65.14 | 72.56 | 76.11 | 13.92 | 5.76 |
| 4× | Matched | 0 | 64.16 | 68.39 | 67.77 | 68.00 | 72.98 | 74.15 | 10.24 | 3.67 |
| 4× | Matched | 1 | 48.96 | 54.62 | 65.33 | 64.81 | 72.43 | 75.91 | 15.04 | 5.78 |
| 8× | Prime | 0 | 51.99 | 54.88 | 54.39 | 54.56 | 57.45 | 58.01 | 3.75 | 2.70 |
| 8× | Prime | 1 | 39.23 | 44.14 | 49.58 | 49.28 | 52.96 | 53.71 | 5.44 | 4.31 |
| 8× | Matched | 0 | 52.44 | 54.72 | 54.26 | 54.46 | 57.29 | 57.88 | 4.11 | 2.79 |
| 8× | Matched | 1 | 40.43 | 44.60 | 50.55 | 50.39 | 54.17 | 55.21 | 6.00 | 4.45 |

Round from the raw counts. For example, $1691/3072$ gives 55.04557…%, hence 55.0% at one decimal and 55.05% at two.

With a shifted view, Kemeny beat the mean in all eight block–seed comparisons for each grid and scale. With no shift, the mean had the highest aggregate recall of the four estimators in every row. The first-view baseline uses all three views to form the shortlist, then only the first to rank it.

### Does the choice among optimal rankings matter?

For the 4× contaminated prime run, 10 of 1,024 trials had no candidates. Of the 1,014 nonempty trials, 984 had a unique optimum. Across all optimal orders the number of correct IDs varied on 12 trials. Summing per-trial minima and maxima gives **1,999 to 2,011** possible hits at the extremes. Even picking the most favorable optimum after seeing truth would leave Kemeny two hits behind the median. This audit uses truth only for scoring. It gives no sampling uncertainty estimate.

## Protocol

1. **Construct the cloud.** For Gram indices 10,001–10,640 and 250,001–250,640, compute $E_1(g_n)=\sum_{p\leq\sqrt{g_n/(2\pi)}}e^{i g_n\log p}/\sqrt p$ using ordinary rational primes. The JavaScript solver uses nine iterations on a Stirling approximation to $\theta(g_n)=n\pi$. In each block, index the first 512 points and reserve the last 128 as queries. Multiply both coordinates by $s=4$ or $8$ without recentering.
2. **Choose anchors.** In the integer square $[-R,R]^2$, take $R$ equal to the ceiling of the largest absolute scaled coordinate in the whole block, plus $\lceil s/2\rceil+4$. This pilot uses the query range as well as the database range to size the grid. Off the axes, a Gaussian prime has prime squared norm. On an axis, its magnitude must be prime and 3 modulo 4. For controls, group full sign-and-swap orbits by integer part of radius and orbit size. Within each stratum, sample as many orbits without replacement as the prime grid contains. Controls can overlap primes. Local spacing, bucket mass and work can differ.
3. **Make three views.** Perturb each coordinate independently with Gaussian noise of standard deviation 0.04 before scaling. In contaminated trials also shift one uniformly chosen view by length 0.35 in a uniform direction, in original units. Seeds are 11, 31, 111 and 311. Each condition restarts the noise stream at seed + 201 and the control shuffle at seed + 23401. Paired conditions share draws, including the unused shift draws. These are 256 distinct query indices repeated across four seeds per row.
4. **Retrieve.** Assign each database ID to its nearest anchor. Each view probes one nearest anchor. Rank the union of these buckets by Euclidean distance separately in each view. Pool the first three IDs from each ranking to give a common shortlist of at most nine IDs. The first view, mean vector and coordinate median each rank this same shortlist by distance to their estimate. Kemeny uses only the three restricted ranking orders. Equal distances use lower database ID, or first enumerated anchor for grid lookups.
5. **Score.** The target is the three nearest database IDs to the unperturbed query, computed by full search. For $h$ retrieved target IDs, the raw JSON fields are sums of $h$ (hits), $\binom h2$ (pairs) and the indicator of $h=3$ (all). The summary divides by $3N$, $3N$ and $N$ respectively. Empty lists score zero. The summary's unique fraction divides by the number of nonempty shortlists.

## What the subset DP proves

Let $w_{ab}$ count ballots that place $a$ ahead of $b$. The minimum total Kendall disagreement on a subset is

$$
D(\varnothing)=0,\qquad
D(S)=\min_{a\in S}\left[D(S\setminus\{a\})+\sum_{b\in S\setminus\{a\}} w_{ab}\right].
$$

For a fixed last item $a$, the sum counts exactly the newly reversed comparisons. Every permutation has one last item, so the recurrence exhausts all orders and the optimizer counts add over tied choices. Start with one empty order. The implementation retains the smallest tied last ID at every step, equivalent to lexicographic minimization of the reversed order. Time is $O(m^2 2^m)$ and storage is $O(2^m+m^2)$ for three ballots on $m\le9$ items.

Exactness applies to the rank disagreement objective on the shortlist. Retrieval accuracy remains empirical. In particular, Kemeny's 4× advantage over the matched grid with contamination was only 10 hits, and the direction reversed at 8×. The trials reuse queries and noise streams. They establish no prime-specific advantage, clustering accuracy, speedup, differential privacy guarantee, supercongruence or quantum unique ergodicity result. Anchor search here is exhaustive.

## References for comparison and inspiration

- Yochay Jerby, [On the Sampling of Certain Dirichlet and Prime Sums at Gram Points and their Viscosity](https://arxiv.org/abs/2610.21952), motivates the underlying cloud. Gaussian-prime anchors are an additional experiment.
- Ravi Andrew Bajaj and Alexander Burns, [Kemeny DP Posets](https://github.com/rbajaj5/kemeny-dp-posets/blob/28a1b9866726456a3c55ad949a449e3a0d841278/src/kemeny_dp/subset_dp.py#L120-L165), provide a comparison for the last-item recurrence. Their solver selects the lexicographically first forward order among optima. This pilot preserves its own last-ID rule.
- Adonai Schlup Sant’Anna, [Nobody needs equations](https://arxiv.org/abs/2410.19976), discusses indiscernibility. The connection here is an analogy with discarding distance magnitudes after constructing ballots. The implementation retains distinct IDs and breaks distance ties deterministically.

The three references supply context only. The reported counts come from this experiment.
