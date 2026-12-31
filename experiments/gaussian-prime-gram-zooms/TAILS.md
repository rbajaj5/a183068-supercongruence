# Do the tails recur in a second block?

**G-GRAM-ZOOM · Numerical follow-up.** Both Gram blocks show long runs of low occupancy relative to rotations. The same search gives ordinary ranks under matched permutations of Gaussian-prime labels. A full precision audit changes one of 385 million unrotated hit decisions. These are exploratory diagnostics of the [original experiment](README.md), inspired by [Jerby, Figure 2](https://arxiv.org/abs/2610.21952). No priority or asymptotic claim is intended.

Run `bash run.sh` and then `bash run_tails.sh` from this directory. The extension uses the original controls and repeats the scan with more accurate Gram coordinates.

![Recurring deficits across zoom and survival curves of the numerical discrepancies](tails.png)

## A repeated peak, a tail average and a run

At each zoom, measure the deficit against the average of 256 orientations. Keep the smaller of the two blocks' deficits, floored at zero. Large values require both blocks to be low at the same zoom.

| Original coordinates | Full sum E | Prime sum E₁ |
|---|---:|---:|
| Largest shared deficit | 3.544 points at 0.621× | 4.247 points at 0.823× |
| Average of the largest 5% of shared deficits | 3.429 points | 4.081 points |
| Longest run above 1.5 percentage points | 91 zooms | 55 zooms |
| First and last zoom in that run | 0.185× to 1.297× | 0.420× to 1.354× |

Each of those runs also maximizes excess area above the threshold for that cloud. These are consecutive sampled zooms on a grid of 32 steps per doubling. The run test does not rule out short interruptions between sample points.

The table below gives inclusive upper-tail ranks. Smaller ranks indicate a more extreme observation. Each of the first three columns already accounts for choosing the sign, cloud and zooms. The last column also accounts for choosing among the three statistics.

| Reference for both Gram clouds | Peak | Top 5% mean | Run area | Combined rank |
|---|---:|---:|---:|---:|
| Rotations, percentage points | 3/256 | 4/256 | 2/256 | **4/256** |
| Rotations, standard deviations | 47/256 | 11/256 | 24/256 | **28/256** |
| Matched prime labels, base bins | 679/1,000 | 826/1,000 | 727/1,000 | **800/1,000** |
| Finer matching | 837/1,000 | 942/1,000 | 837/1,000 | 925/1,000 |
| Broader matching | 322/1,000 | 565/1,000 | 558/1,000 | 449/1,000 |
| Additional small-prime sieve | 752/1,000 | 544/1,000 | 761/1,000 | 654/1,000 |

Allowing selection between Gram clouds and their differences from the uniform-time controls, plus both rotation units, gives **11/256** for rotations. Searching the two families under base label matching gives **943/1,000**. In the additional sieve the contrast alone gives 72/1,000 and its broader search gives 122/1,000. See [family results](tail_summary.csv), [joint searches](tail_joint.csv), [individual directions](tail_details.csv) and [observed zoom profiles](tail_profiles.csv).

The evidence depends on what is held fixed. Rotation preserves all radii and relative angles while changing alignment with the real axis. Matching holds the observed geometry fixed and moves labels only among eligible comparable lattice sites. The coarse cells responsible for the largest rotation deficits have no movable prime labels in the base comparison. A small orientation rank therefore cannot establish a prime-specific law.

### Calculation

Let $X_{b,c}(s)$ be a centered score in block $b$, cloud $c$ at zoom $s$. A column represents the observation or a reference grid applied jointly to both blocks. For each sign $d$ in $\{-1,1\}$ compute

$$
U_{c,d}(s)=\max\{0,\min(dX_{1,c}(s),dX_{2,c}(s))\}.
$$

Use the original eligibility rules in both blocks, including the minimum mass of 100. The rotational percentage-point variant uses the same eligible set as the standardized rotation scores. For each cloud and sign, calculate the following.

1. **Peak** is the maximum of $U$.
2. **Upper-tail mean** is the average of the largest $\lceil 0.05m\rceil$ entries among $m$ jointly eligible zooms. These points need not be adjacent.
3. **Run area** is the largest sum of $(U-1.5)/32$ over a contiguous run with $U>1.5$. A missing or ineligible zoom breaks the run. The units are percentage points or standard deviations times doubling intervals. This is a discrete rectangle sum.

For every column take the maximum of each statistic over both signs and clouds. Rank each maximum against all columns including itself, counting ties as at least as extreme. Within a column take its smallest rank, then count the columns whose smallest rank is at most that small. This second ranking accounts for statistic selection while preserving dependence across zoom, sign, cloud and time block. It does not require independent zooms or independent Gram samples.

Each matching rule has its own reference law. No resample indices are paired across rules. These rankings describe specified searches, without discovery guarantees for other statistics, cutoffs or model choices. The 5% and 1.5 thresholds were chosen after seeing the original experiment. Both time blocks were already available. This follow-up is exploratory.

## Continuous rotation tails at the selected zooms

For each circle, intersect its arc in the first quadrant with every eligible prime square. Shift the endpoints back by the sample angle modulo 90°. Sorting all entrances and exits partitions the orientation range into intervals on which the count is constant. Weight by interval length. This integrates over continuous orientation at a fixed zoom to floating-point accuracy. All 2,048 counts at the original angle grid and all eight previously computed means were checked.

| Sum and selected zoom | First-block lower tail | Later-block lower tail | First-block mean of worst 5% | Observed first-block gap |
|---|---:|---:|---:|---:|
| E at 0.522137× | 0.5404% | 1.4747% | −3.6390 points | −3.6661 points |
| E₁ at 0.840896× | 0.6824% | 1.2674% | −4.3207 points | −4.3434 points |

For the prime sum the first-block lower tail covers a total of **0.6142° out of 90°**. It can consist of disconnected intervals. The strict tail is 0.6243% of the angle range. Atoms arise because one hit changes the count by an integer. The 5% means take the necessary fraction of the boundary atom. These zooms were selected from the first block, so the angular masses are descriptive. Use the scan ranks above for the zoom search.

[Angular tails](angular_tails.csv) includes strict and inclusive tails, both tail means and the signed gaps. The row marked `larger_gap` uses the maximum of the two signed gaps at the same angle. Its lower tail measures both gaps falling below the same threshold. The two marginal tail fractions must not be multiplied.

## Numerical error tails

The earlier figure below $3\times10^{-10}$ applied to the largest discrepancy at **18 spot-checked indices**. It was never a uniform error bound. Across all 500,000 indices and both sums, an independent extended-precision implementation found **47,978 of 1,000,000** absolute differences above that threshold. Refining borderline cases at 50 decimal digits gives **47,977**.

| Block and sum | 99th percentile | Mean of worst 1% | Maximum | Refined count above threshold |
|---|---:|---:|---:|---:|
| First E | 3.62e−10 | 5.24e−10 | 1.83e−9 | 4,081 |
| First E₁ | 1.69e−10 | 2.12e−10 | 6.08e−10 | 123 |
| Later E | 9.15e−10 | 1.28e−9 | 4.25e−9 | 36,681 |
| Later E₁ | 3.86e−10 | 4.65e−10 | 9.77e−10 | 7,092 |

The second implementation uses Newton inversion of an eight-term asymptotic expansion of the Riemann–Siegel theta function, extended-precision trigonometry and reverse summation. The largest discrepancy at $E(g_{422321})$ was $4.2474\times10^{-9}$ against extended precision and $4.2470\times10^{-9}$ against 50-digit mpmath. The 1,482 high-precision comparisons at 1,459 indices covered the original spot checks, the ten largest discrepancies per cloud, cases within $2\times10^{-12}$ of the threshold and points close to rounding boundaries. The largest difference between the extended and 50-digit values in that sample was $7.61\times10^{-13}$. These checks supply numerical evidence, without interval certification.

### One correction to the original table

Among 385,000,000 unrotated classifications, four changed nearest cell and one changed primality. At $n=191345$, $s=2^{168/32}$, the prime sum moved from $92-38i$ to $93-38i$. Its new norm 10,093 is prime. The audited rate is **43,870/250,000 = 17.5480%**, up 0.0004 percentage points. The original [scale table](scales.csv) is retained for replication. Use the [audited Gram hit counts](audited_gram_hits.csv) for corrected unrotated rates.

[Complex error summaries](precision_tails.csv) · [50-digit checks](precision_checks.csv) · [Cell boundaries](precision_boundaries.csv)

### Sensitivity of the rankings

For a separate rerun we converted the extended-precision Gram coordinates back to binary64 for the original grid code. We recomputed the 256 orientations at every sampled zoom, rebuilt the matched grids and repeated the recurrence tests. Uniform-time data were held fixed. Among 394,240 rotation-count entries across the four Gram series, 108 changed, each by one hit. **All 12 family-level and all five joint combined ranks were unchanged.** This rerun targets the sampled tail statistics. It does not certify every continuous zoom breakpoint.

[Rotation sensitivity](rotation_sensitivity.csv) · [Rechecked family tests](rechecked_tail_summary.csv) · [Rechecked joint tests](rechecked_tail_joint.csv) · [Rechecked angular tails](rechecked_angular_tails.csv)

### From sampled cell checks to all integrated weights

The inverse check now covers all 3,776,201 eligible lattice orbits for each of eight clouds in each of 12 doubling intervals. For each folded point with coordinates $x\ge y>0$, enumerate candidate vertical strips and intersect

$$
[u,v] = [s_0,2s_0]\cap [(a-1/2)/x,(a+1/2)/x]\cap [(b-1/2)/y,(b+1/2)/y].
$$

A positive-length intersection contributes $\log_2(v/u)$, evaluated using extended-precision `log1p`. This calculation uses the original binary64 coordinates. It tests the integration algorithm separately from precision of the input cloud.

Of 362,515,296 orbit–cloud–interval comparisons, 5,733,595 weights were positive and the two methods agreed on every zero versus nonzero decision. Among positive weights, the 99th percentile absolute difference was $3.64\times10^{-14}$ and the worst 1% averaged $3.26\times10^{-12}$. The maximum was $5.55\times10^{-9}$ in integrated count units, at orbit $(4,1)$ in the later prime cloud over $[2,4]$. This amounts to $2.22\times10^{-12}$ percentage points for that orbit. The [complete audit by interval](inverse_all.csv) includes the zero counts and error tails.

## Reproduction and scope

Use the [original prerequisites](README.md#reproduction) on little-endian Linux with at least 64 significand bits in C++ `long double` and a matching NumPy long double representation. The audit adds several minutes and temporarily rebuilds the matched grids. Keep intermediate files between runs.

```bash
bash run.sh
bash run_tails.sh
```

The second script tests rank ties, missing-zoom breaks, opposite signs, the fractional boundary atom for tail means and direct counting at random angles. It then builds all tables, repeats the sensitivity analysis and checks relationships among outputs. The original computation and its follow-up use separate tables so the historical findings remain reproducible.
