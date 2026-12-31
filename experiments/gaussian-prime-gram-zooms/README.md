# Gram clouds and the Gaussian-prime grid

[Yochay Jerby’s Figure 2](https://arxiv.org/abs/2610.21952) got us wondering what happens if we lay a cloud of points over the Gaussian primes and give it a spin.

Each red dot comes from [a sum over ordinary primes](#definitions-and-coverage) evaluated at a Gram point. A dot scores a hit if it lands in a blue square. Turn the cloud by 90° and the same dots score, since multiplying by $i$ preserves Gaussian primality. **Try 45° instead.**

![At 0°, 45° and 90°, the same cloud lands in Gaussian-prime squares 61,424, 82,058 and 61,424 times.](Gram-Quarter-Turn.png)

Look at the four squares centered at $(\pm1,\pm1)$, the four associates of $1+i$. They account for **17,719 of the 20,634 extra hits** at 45°. On the next 250,000 points, the count goes from 64,833 to 84,618 at the same zoom. The four squares again account for most of the increase (85%).

<details>
<summary>Try the three angles in Python</summary>

Run this from the experiment directory with NumPy, SciPy and mpmath. The zoom $2^{-1/4}$ came from the [first scan](#main-results). The last column counts hits in the four squares around the origin at squared distance 2.

```python
import numpy as np
from clouds import gram, sums, N
from grids import sieve

for start in (1, N + 1):
    _, cloud = sums(gram(np.arange(start, start + N)))
    for angle, turn in [(0, 1), (45, (1+1j)/np.sqrt(2)), (90, 1j)]:
        z = cloud * 2**(-1/4) * turn
        x, y = np.floor(np.abs([z.real, z.imag]) + 0.5).astype(int)
        norm = x*x + y*y
        prime = sieve(norm.max())
        on_axis = prime[x+y] & ((x+y) % 4 == 3)
        hits = np.where(x*y == 0, on_axis, prime[norm])
        print(start, angle, hits.sum(), (norm == 2).sum())
```

</details>

**Can those primes help us find neighbors?** Take three blurry views of one point and push one view off to the side. We let the views [vote on the three nearest neighbors](NEIGHBORS.md). In a second experiment we asked which grid could [find the most true neighbors in 32 guesses](BUDGET.md). At 4× with one shifted view, the prime grid beat the average of the first group of grids but fell just behind the average of a more closely matched group.

**G-GRAM-ZOOM · Numerical observation.** At 0.840896×, the prime-sum cloud hit Gaussian-prime cells 4.34 percentage points less often than its average over rotations. The next 250,000 Gram points gave a 4.24-point deficit at the same zoom. The scan found no stable preference for Gaussian-prime labels at finer zooms. The grid observations use no supercongruence assumption.

[Methods](#definitions-and-coverage) · [Reproduce with `bash run.sh`](#reproduction) · [Scan results](scan_summary.csv) · [Result index](../../RESULT_INDEX.md#g-gram-zoom--gram-clouds-on-a-gaussian-prime-grid)

<details>
<summary>More experiments with these clouds</summary>

**[Eñe covariance at every integer lag](LAGS.md)** · [Test results](lag_summary.csv) · [One-pair calculator](lag_query.py) · [Grok audit prompt](GROK_LAGS.md)

The order at 1 gives the zero-lag case. Keeping the second tensor factor on that eigenspace gives all signed lags. We tested every pair across 385 zooms and six series at 16 lags, and proved sharp thresholds for recovering prime overlaps from one exact covariance.

**[Eñe products and covariance](ENE.md)** · [Local determinants and information](LOCAL.md) · [Angular Hecke family](HECKE.md) · [Supercongruence](CM_REFINEMENT.md) · [Rare tails](SMALL.md) · [Noise stability](NOISE.md)

One exact determinant recovers every split-prime count in a histogram. Across 2,310 histograms, 17,776 occupied entries disappeared from the reduced denominator by cancellation. The reconstruction recovered all of them. We also give a proof of a unit-root refinement, an exact alternation criterion and bounds on the frequency of exceptions.

**[Ising ladders and spectral allocation](ISING.md)** · [Third Gram block](holdout.csv) · [Nine grid rules](ising_coarse.csv)

The prime sum stays below its rotation mean on all nine grids at 33 sampled zooms from 0.557× to 1.114× in both original blocks. The all-grid window ranks 1/64 against rotations and the separate matched-label search gives 597/1,000. The follow-up freezes the leading zoom direction from block one and tests it through Gram index 750,000.

**[Tail analysis and precision audit](TAILS.md)** · [Corrected Gram hit counts](audited_gram_hits.csv) · [Recurrent tail tests](tail_summary.csv)

Both blocks show a rotation deficit above 1.5 percentage points at 91 consecutive sampled zooms for E and 55 for E₁. The base matched-label test gives a combined rank of 800/1,000. The audit corrected one hit for E₁ at 38.0546×. All combined recurrence ranks survived the precision rerun.

</details>

## Main results

![Grid overlays and scale scans](overview.png)

Multiplying a plotted value by $s$ and rounding each coordinate gives the nearest Gaussian integer. A hit means that this integer is prime. The orientation gap is the observed hit rate minus its mean over rotations. Values in this table use the angular integral. The first block selected the zoom with the largest absolute orientation gap on the 385-point scan for each sum. The second block uses those same zooms.

| Sum | Zoom | First hit rate | Rotation mean | Gap in percentage points | Later gap at same zoom | Uniform-time gap, first block |
|---|---:|---:|---:|---:|---:|---:|
| Full E | 0.522137 | 14.6624% | 18.3285% | −3.6661 | −3.3868 | −0.0727 |
| Prime E₁ | 0.840896 | 24.5696% | 28.9130% | −4.3434 | −4.2384 | −0.0002 |

At 0.840896×, 61,424 of the 250,000 prime-sum points hit. The four cells at (±1, ±1) contributed 19.9072% of all points, versus 23.3322% under rotation. This accounts for about 79% of the net deficit. The eight cells obtained from (2,1) contributed a further −0.9593 percentage points. The axes at distance 3 offset a small part. At this scale all occupied prime labels are fixed under the matched design. There is **no exchangeable prime-versus-composite comparison** there.

The highest raw rates over *every cell change* on [1/16, 256] were 41.3076% near 2.043725× for E and 46.5816% near 1.877771× for E₁. At those same zooms the continuous-angle means were 41.4835% and 46.8289%. Dense occupancy alone therefore supplies no evidence of excess.

The largest absolute standardized matched-grid departure in the first block was for E at 51.535691×. The excess was +0.2108 percentage points, with within-stratum correlation 0.01416. In the next block, at that same zoom, it was +0.0195 points and correlation 0.00114. The largest standardized departure in the second block was for E₁ at 206.142762×. The correlation there was 0.00898, compared with 0.00200 in the first block.

### How unusual are the peaks?

Each entry below compares the largest absolute standardized departure across **both Gram clouds** and all eligible scales or intervals to the corresponding maximum on each of 999 matched grids. The tail fraction includes the observed grid. The two blocks use the same reference law. The two scan types are calibrated separately.

| Matching scheme | First, 385 zooms | Later, 385 zooms | First, 12 intervals | Later, 12 intervals |
|---|---:|---:|---:|---:|
| Base | .164 | .477 | .341 | .078 |
| Finer bins | .560 | .777 | .978 | .639 |
| Broader bins | .307 | .086 | .067 | .017 |
| Extra small-prime sieve | .270 | .040 | .024 | .007 |

Some comparisons show small tail fractions. For example, with the additional sieve the 128–256 interval gives +0.0201 percentage points for E in the first block and +0.0268 for E₁ in the later block. The corresponding uniform-time excesses are +0.0154 and +0.0256 points. Tighter radial and angular matching greatly reduces the apparent high-zoom effect. The difference between Gram and uniform-time samples also has occasional spikes, including a later E₁ spike at 72.882×. In the base model the interval scan of the two Gram-minus-time differences gives .752 and .288. The additional sieve gives .480 and .005, with different peak intervals. All these are exploratory checks. No single correction covers every alternative matching rule, period, statistic or model choice.

For comparison, the unstandardized maximum orientation gap over the two red clouds and 385 zooms ranked 2 of 256 in the first block and 3 of 256 in the next. Standardizing each zoom by its orientation spread changes these ranks to 90 and 16. Large coarse-scale gaps and unusual fine-scale fluctuations address different questions. Rotations are a geometric reference because the real axis has a distinguished role in Gram sampling. The matched grids are artificial controls and do not give a generative law for primes. None of the ranks assumes 250,000 independent observations. The later block is disjoint, with the same deterministic construction.

## Definitions and coverage

The source uses ordinary rational primes in E₁. For each n, θ(gₙ) = nπ, with the continuous Riemann–Siegel theta function. Set m = floor(sqrt(t/(2π))). Sum exp(i t log k)/sqrt(k) over k = 1,…,m for E and over the rational primes up to m for E₁. The first block uses n = 1,…,250,000 and the later block uses 250,001,…,500,000. The endpoints are about 170571.360712 and 319388.192375. Each comparison series consists of 250,000 midpoint times uniformly spaced in the corresponding interval, starting at time zero for the first block. The blue sampling cadence in the original image was not verified. No points were recovered from raster colors.

Keep the original origin and units, including the k = 1 term in E. No translation, centering, nonlinear warp or fitting of the scale units is applied. Let M(a,b) be the [Gaussian primality indicator](https://mathworld.wolfram.com/GaussianPrime.html). Off the axes, test a²+b² for ordinary primality. On an axis, the nonzero magnitude must be a prime congruent to 3 modulo 4. Zero and units fail. Half-cell ties round away from zero. The hit rate is the average of M(round(s Re z), round(s Im z)). It is a cell statistic, not an exact coincidence count.

* **Continuous raw sweep.** For a coordinate of magnitude x > 0, the rounded coordinate changes only at (k + 1/2)/x for k ≥ 0. The event sweep sorts and groups those quotients and updates the counts. It visits all changes on [1/16,256], including both endpoints. The two original clouds have 135,501,331 and 96,610,946 distinct crossing scales respectively. Floating-point rounding limits the precision of the reported locations. Each extremum reports the earliest attaining scale under binary64 quotient arithmetic.
* **Continuous matched comparison.** For each doubling interval starting at 2ʲ, j = −4,…,7, the time spent in each rounded cell between zooms u and v is weighted by log₂(v/u). The weights sum to one per point across all cells in the interval. Summing the weights for each symmetry orbit gives an exact piecewise-constant integral up to numerical error. This includes every intervening scale. Short-lived effects can average out. It does not compute a supremum of the standardized score over continuous zoom.
* **Discrete comparison.** The per-zoom rotations, correlations and matched-grid maxima use s = 2^(j/32), j = −128,…,256. There are 32 steps per doubling. For rotations the same angles jπ/512, j = 0,…,255, act on every point at all scales. At the two selected zooms and individual raw maxima, angles.py independently integrates the covered arc lengths of each circle over a quadrant. This continuous angular mean agrees with the 256-angle approximation at the selected zooms to within 0.001 percentage point.
* **Limits.** The scan covers a factor of 4,096 in scale. It makes no claim about arbitrarily large scales. The [nine-grid follow-up](ISING.md) varies the origin, cell aspect ratio and distance rule at all 385 sampled zooms. It covers a finite set of perturbations.

### Symmetry

For a centered square grid the nearest-cell mask satisfies M(iz) = M(z) = M(conjugate z). For any radial slice, averaging a cloud over these eight symmetries leaves its hit rate unchanged at every zoom. Equivalently, only cos(4kθ) components of the cloud contribute to the unrotated angular overlap. The visually prominent third harmonic cannot contribute directly. For a perfectly threefold-symmetric cloud the first possible shared nonconstant frequency is 12. The measured clouds need not have exact threefold symmetry. A change of center can mix harmonics.

## How the matched test works

Fold each lattice point to one orbit a ≥ b ≥ 0 by taking absolute coordinates and sorting. Use off-axis representatives a > b > 0 with gcd(a,b) = 1 and opposite parity, which includes all possible off-axis Gaussian primes except the orbit of 1+i. Axis hits, 1+i, excluded sites, and strata with constant labels stay fixed. They cancel in differences and provide no inferential power. The reference universe extends in radius to 2^12.25, beyond every possible rounded point in these runs. It includes unoccupied sites within each stratum.

The base strata cover 1/4 octave in log₂ radius and 7.5° of angle after folding to [0°,45°]. The fine strata use 1/16 octave and 3.75°. Broad strata use 1/2 octave and 15°. The sieved variant retains the base bins and fixes sites whose norms are divisible by 5, 13 or 17. Each draw shuffles the prime flags within each stratum while preserving its prime count and every symmetry orbit. Each replicate uses a common randomized grid for all zooms and samples within a scan. The simulation draws from a finite urn without replacement. Unvisited sites stay in the urn. Different scan types and matching schemes may use different active sites.

For weights Hᵢ and flags Pᵢ in a stratum with m sites and k primes, write p = k/m. The centered count is Σ Hᵢ(Pᵢ − p). Under a uniform permutation its expectation is zero and variance is

    [k(m−k) / (m(m−1))] × Σ (Hᵢ − mean(H))².

Sum over independent strata. Divide the centered count by 2,500 for percentage points, or by its permutation standard deviation for z. The within-stratum Pearson coefficient uses the same centered numerator divided by the product of the Euclidean lengths of the two within-stratum residual vectors. Its domain includes all sites in touched mixed strata, including zeros. Small supports can yield unstable correlations. Blank values indicate undefined or excluded scores. For a Gram-minus-time contrast H is the signed difference of orbit counts. The z scans require nonzero dispersion and at least 100 samples of interchangeable mass, or 100 in each series for a contrast. For rotation z scans the threshold is 100 mean hits per series. Unstandardized scans include all scales. The tail fraction uses the observed result plus the number of control maxima at least as extreme, divided by the full reference size including the observation.

## Reproduction

Use a little-endian Linux machine with a C++17 compiler and OpenMP. The run used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0, pandas 2.2.3, Matplotlib 3.10.8 and g++ 14.2. Run from this directory in a clean working copy. The script regenerates the checked-in tables and figure. Allow several minutes, at least 2 GB of free disk and several GB of RAM. Generated arrays remain in that directory. The seeded random sampling uses the C++ standard library, so a different compiler library can change Monte Carlo ranks slightly.

```bash
python3 -m pip install numpy scipy mpmath pandas matplotlib
bash run.sh
```

The script recomputes the original samples, controls and figure. Then run `bash run_tails.sh` for the [precision audit](TAILS.md) and `bash run_ising.sh` for the [Ising and spectral tests](ISING.md). Finally run `bash run_angular.sh` for the [angular family](HECKE.md) and [local determinants](LOCAL.md). The checked tables are included so the results can be inspected without rerunning the computation.

| File | Contents |
|---|---|
| overview.png | Reconstructed overlays and two kinds of excess |
| scales.csv | 385 zooms for each period and series. E and P are the two Gram clouds. timeE and timeP are uniform-time controls |
| octaves.csv | Log-integrated statistics over each doubling interval |
| extrema.csv | Exhaustive raw extrema, boundary counts and event counts. The gram and later prefixes refer to the two Gram blocks |
| scan_summary.csv | Maximum absolute scores and reference ranks, separately by family, metric, block and control |
| decomposition.csv | Cell contributions grouped by squared norm at the selected zooms, using 256 orientations |
| angular_means.csv | Angular integrals per orbit for the selected zoom and raw peak of each series |
| checks.txt, inverse.log, angle.log, report.log | Numerical validation and selected diagnostics |

Columns ending in _pp measure percentage points. A _rho column is the within-stratum correlation. A _mobile_mass column counts total weight in bins where label permutations can move prime flags. Quantile columns are pointwise 2.5% and 97.5% limits of control gaps. The maximum tests are in scan_summary.csv.

The original checks cover 18 Gram points with 40-digit arithmetic, 235 independently inverted cell integrals, all sweep endpoints, the eight global raw maxima, agreement of independent primality implementations at every sampled zoom, and simulated versus analytical moments. Those 18 indices gave discrepancies below 3 × 10⁻¹⁰. Across all 500,000 Gram points the largest observed difference was about 4.25 × 10⁻⁹. The [expanded audit](TAILS.md#numerical-error-tails) checks both sums at every Gram index and all eligible integrated orbit weights. An inverse cell check intersects the scaled preimage of a single cell with each doubling interval, independently of the trajectory stepping logic.
