# Can Gaussian primes help find the three nearest neighbors?

You see the same point three times. Each view is a little blurry, and one has drifted off to the side. You can check distances to just 32 of the 4,096 points in the [cloud](README.md). Which 32 would you pick?

We used Gaussian primes as landmarks. We grouped the 4,096 points by their nearest landmark. Each view suggests its nearest nonempty group, then its next nearest, and so on. We pool the suggestions at each step, skip repeats and draw lots if the last batch takes us over 32. Then we check how many of the original point’s three nearest neighbors made it in.

At 4×, the prime grid caught **39.01%** of those neighbors (19,176 of 49,152). Grids that matched the primes by radius band and symmetry averaged 38.52%. When we also kept the axes and diagonals fixed and required coprime coordinates of opposite parity elsewhere, the average rose to **39.55%**.

The prime grid beat the first group’s average in all 16 settings, both at finding candidates and after the three views voted on the final ranking. It beat the stricter group’s average for candidate recall in 10 of 16 settings, though it trailed in the main test above. The settings share data and some gaps are tiny. How much of this comes from the spacing of the landmarks? We still can’t pin down an advantage specific to primality.

[Experiment](budget.py) · [Raw counts](budget_counts.csv) · [Paired comparisons](budget_summary.csv) · [How to reproduce](#reproduction) · [Earlier pilot](NEIGHBORS.md)

## Primary comparison

The table gives recall@3 at 4× with one shifted view and B = 32. Grid families are averages over 31 controls each. The last column counts bucket entries examined per query before the priority cutoff.

| Grid | Candidate | Shortlist | Kemeny | Median | Mean | IDs scanned |
|---|---:|---:|---:|---:|---:|---:|
| Gaussian primes | 39.01% | 36.81% | 31.97% | 32.27% | 27.94% | 103.68 |
| Shell and orbit size | 38.52% | 36.27% | 31.54% | 31.85% | 27.50% | 106.29 |
| Stricter lattice control | 39.55% | 37.22% | 32.20% | 32.51% | 28.15% | 103.09 |

Against the original controls, prime candidate recall exceeded the family mean in **16 of 16 blocks**, yet beat just **19 of 31 individual grids** when averaged across blocks. Against the stricter controls, the counts were **0 of 16 blocks** and **1 of 31 grids**. A consistent difference from the mean can coexist with substantial variation among grids.

| Endpoint | Prime minus shell control | Prime minus stricter control |
|---|---:|---:|
| Candidate recall | +0.50 [+0.19, +0.81] | −0.53 [−0.71, −0.36] |
| Candidate recall averaged over within-layer orders | +0.38 [+0.08, +0.69] | −0.62 [−0.78, −0.46] |
| Kemeny recall | +0.43 [+0.19, +0.67] | −0.23 [−0.36, −0.10] |

All gaps are in percentage points, computed before rounding. Brackets give the central 95% of paired block and grid resamples. The independent layer calculation retains both signs after removing within-layer random ordering as a source of variation.

## How scale changes the answer

At **8×** under the same contamination and 32-ID budget, prime candidate recall was 68.58%, versus 66.28% for the shell controls and 68.36% for the stricter controls. The prime gap was +2.29 points [+1.81, +2.78] against the first family and +0.22 [−0.09, +0.54] against the second. After Kemeny reranking, the latter gap was just +0.006 points [−0.26, +0.26]. The choice of scale matters more here than switching between these grids.

![Prime recall minus control means across budgets and scales for the shifted trials](budget_deltas.png)

## What counts as equal work?

Each query is allowed **exactly B distinct database IDs** before reranking, for B in {16, 32, 64, 128}. Candidate recall@3 is the fraction of the three true neighbors present in those B IDs. It isolates routing quality and bounds the recall of any final top three drawn from them. Kemeny recall@3 measures the actual three IDs returned after aggregation.

1. Assign each indexed point to its nearest anchor. Build a search tree on occupied anchors. For each of three noisy views, order those anchors by distance to that view.
2. Layer $r$ pools the three anchors at rank $r$ across the views. Skip any bucket already visited. All its database IDs enter at the same layer. Within each layer, order IDs by a pseudorandom 64-bit priority keyed to the block, query and database ID. Break equal priorities by lower ID. All grids, scales, budgets and shift conditions share the same priorities. The ordering uses neither clean query coordinates nor database-to-query distances.
3. Stop after B unique IDs, extending to the next layer when necessary. Since each database ID belongs to exactly one bucket, even one complete anchor traversal covers the database. The program checks the full ordered trace for uniqueness and range on every trial. All queries filled every budget. The four budgets are nested prefixes. Running the shorter prefixes separately is tested against the joint run.
4. Within a prefix, rank by distance from each view. Pool those three top-three lists to obtain at most nine IDs. Use the [pilot](NEIGHBORS.md) Kemeny objective, with lower-ID distance ties and the smallest tied last ID in the subset DP. A transitive majority order attains every pairwise lower bound, so it can be returned directly. Cyclic majorities use the exact DP. Coordinate median and mean rerank the same shortlist. Truth is the three exact nearest IDs among all 4,096 points to the unperturbed query.

Equal B fixes the number of distinct database points scored by the three views. Routing, examining bucket member IDs, selecting by priority and reranking the shortlist still cost work. In particular, the last layer can expose many more IDs than are scored. All layer, bucket and scanned-ID counts describe the logical prefix, independent of batched tree lookahead or retries. This test makes no equal-time or speedup claim.

## Sampling and matching

- **Gram clouds.** For $j=0,\ldots,15$, take 5,120 consecutive indices starting at $1{,}000{,}001+10{,}000j$. Generate the same rational-prime sum $E_1(g_n)$ with [clouds.py](clouds.py). Each block uses its first 4,096 IDs as the database and the next 1,024 for queries. Blocks share no indices. All are beyond the previous 750,000-index scan. There are 81,920 distinct Gram indices and 16,384 unique queries. The databases are separate, each with its own neighbor truth.
- **Observation model.** Each query has three noisy views. Independent coordinates have Gaussian noise of standard deviation 0.04. For the shifted condition add a length-0.35 offset at a uniform angle to one uniformly chosen view. The unshifted condition reuses all noise draws. Apply the 4× or 8× scale to both cloud and views afterward. The larger database, expanded probing and fixed budgets change the task relative to the pilot.
- **Gaussian primes.** Use the fixed square $[-64,64]^2$ at both scales, chosen without query-dependent resizing. Check that all scaled points and views lie at least eight units inside the boundary. Off-axis sites have prime squared norm. Axis magnitudes must be prime and congruent to 3 modulo 4.
- **Matched controls.** Construct 31 random grids. Group sign-and-coordinate-swap orbits by integer part of Euclidean radius and orbit size. In each group sample the same number of whole orbits as in the prime grid, uniformly without replacement. Sample from all eligible positions, allowing overlap with primes.
- **Sieved controls.** Construct 31 further grids with the same counts. Freeze the prime grid's axes and diagonals. Limit ordinary eight-point orbits to coprime coordinates of opposite parity. Some strata then have very little freedom. In the open disk of radius 8, 68 of 76 prime sites are compulsory in this stricter design, versus 12 in the original matching. The stricter comparison has limited power to distinguish the remaining prime labels near the origin.
- **Pairing.** Every grid has 2,792 sites. The same 31 grids per family are reused across blocks, budgets, scales and shifts. PCG64 seeds are triples starting with 183068. The other two entries are (11, replicate) for matched grids, (12, replicate) for sieved grids, (21, block start) for perturbations, and (22, block start) for priorities. Replicates run from 1 through 31. Each query gets one shared realization per condition.

## Uncertainty and checks

For each endpoint, subtract each control grid's value from the prime value within each block. Average these paired differences equally across the 16 blocks and 31 grids. Resample 16 block indices and 31 control indices with replacement, independently, and take their Cartesian product. A sampled grid is reused across all sampled blocks. Report the 2.5th and 97.5th percentiles across 20,000 such draws, using PCG64 seed triples (183068, 31, 0) and (183068, 32, 0).

These are pointwise sensitivity ranges for the observed blocks and control ensemble. Gram indices are deterministic, and controls and noise draws are reused. We do not count repeated views or control pairings as independent queries or interpret the prime grid as an exchangeable random draw. The 4× shifted, B = 32 candidate endpoint was chosen before the run. Other budgets, scales, rerankers and the more restrictive matching are diagnostic comparisons. No simultaneous inference is claimed.

For a separate check, [budget_expected.py](budget_expected.py) recomputes the 4× shifted panel from dense anchor distances and averages over uniform within-layer orders. If a layer has $m$ IDs containing $h$ true neighbors and the prefix takes $r$ of them, its expected contribution is $rh/m$ for $m>0$, with minimum $\max(0,h+r-m)$ and maximum $\min(h,r)$. This follows by symmetry and counting the available non-neighbors. Summing the bounds checks all 4,032 corresponding hit counts. This ideal uniform-order calculation removes the priority lottery only. It leaves the noisy views fixed.

## Reproduction

Tested on Linux with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, GCC 14.2.0 and Matplotlib 3.10.8 for the optional plot. Use a fresh output directory. The runner compiles the [C++17 scoring code](budget_kernel.cpp) into a temporary shared library. No cloud downloads are required.

```sh
cd experiments/gaussian-prime-gram-zooms
export OPENBLAS_NUM_THREADS=1
out=$(mktemp -d)
python3 test_budget.py
python3 budget.py --jobs 6 --out "$out"
python3 budget_expected.py "$out"
python3 budget_summary.py "$out"
for f in budget_counts.csv budget_expected.csv budget_summary.csv; do
    cmp "$f" "$out/$f" || exit 1
done
python3 plot_budget.py "$out"
```

[Reference tests](test_budget.py) enumerate grid labels independently, compare dense per-ID arrival ranks against actual traces, check routing when truth changes, and use the earlier first-item solver for exact Kemeny comparisons. A six-ID fixture exhausts 720 priority permutations to check the expectation and bounds. Small floating-point differences across platforms can affect rankings or final decimal places.

- [Raw results](budget_counts.csv) contain one row per block, grid, scale, shift and budget. The five hit columns count recovered true IDs. Divide by three times the query count for recall. Divide layers, buckets and scanned by the query count for per-query work. Scored equals B times the query count.
- [Conditional expectations](budget_expected.csv) contain expected, minimum and maximum candidate hits per shifted 4× cell under within-layer reordering.
- [Paired summaries](budget_summary.csv) contain percentages or work per query, prime-minus-control gaps, resampling ranges, control extrema and counts of strictly higher prime values and ties. For work measures, higher means more work. [Summary code](budget_summary.py) checks the design, nesting and hit bounds before computing contrasts.
