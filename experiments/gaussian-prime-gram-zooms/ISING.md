# Does the same deficit survive a change of grid?

**Yes for the prime sum relative to rotations.** In the interval 0.5572× to 1.1144×, the prime sum fell below its rotation average at all 33 sampled zooms, under nine grid rules, in both original Gram blocks. The 594 gaps ranged from −4.881 to −1.664 percentage points. This sign check uses the raw counts, before Ising smoothing. The full sum was more sensitive. A quarter-cell shift reversed its sign at the original selected zoom.

**Evidence for a special role of Gaussian-prime labels remains limited.** Under matched relabeling, the strongest sustained Ising score ranked 597/1,000. The leading spectral direction from block one captured 74.1% of the full sum’s smoothed variation in block two and 66.6% in a new third block. Both the reference distribution and the amount of smoothing matter.

[Original experiment](README.md) · [Precision and tail audit](TAILS.md) · [Reproduce](#reproduction) · [Third-block table](holdout.csv)

![Coarse gaps across nine grids, the shared deficit over one doubling and the shares captured by frozen spectral directions](ising.png)

## What changing the grid does

Let $(x,y)=s(\Re z,\Im z)$. Round to the nearest integer in each coordinate, with half ties away from zero, unless a different metric is specified. The Gaussian-prime labels on integer pairs are the same throughout. Shifts act on the scaled point, so a positive shift in $x$ moves the physical origin in the opposite direction.

| Geometry | Coordinates or squared distance |
|---|---|
| Center | $(x,y)$ |
| Four quarter-cell shifts | $(x\pm1/4,y)$ or $(x,y\pm1/4)$ |
| Two rectangular grids | $(1.1x,y/1.1)$ or $(x/1.1,1.1y)$, preserving cell area |
| Two oblique metrics | Minimize $u^2+v^2+2\rho uv$ for $u=x-a$, $v=y-b$, $\rho=\pm1/2$ over integer pairs $(a,b)$ |

For the oblique metrics, start from the coordinate rounding. For residuals $u,v$ at that site, the largest improvement from one axis step is $2\max(|u+\rho v|,|v+\rho u|)-1$. Move only for a positive improvement, preferring the $x$ direction for equal improvements. To see why this suffices, at a minimizing site the two absolute values must be at most $1/2$. Inverting the matrix shows that both residuals are at most 1 in magnitude. It therefore suffices to consider offsets of at most one in each coordinate from the rounded site. A diagonal step $(a,b)$ with $a,b\in\{-1,1\}$ costs at least $2+2\rho ab-|a+\rho b|-|b+\rho a|=0$ relative to staying put.

| Rotation gap at earlier selected zoom | Center | Add ¼ to x | Subtract ¼ from x | Range across all nine |
|---|---:|---:|---:|---:|
| E, 0.5221×, block 1 | −3.666 | +0.978 | −7.087 | −7.087 to +0.978 |
| E, 0.5221×, block 2 | −3.387 | +1.128 | −6.678 | −6.678 to +1.128 |
| E₁, 0.8409×, block 1 | −4.342 | −4.794 | −3.449 | −4.794 to −3.221 |
| E₁, 0.8409×, block 2 | −4.238 | −4.631 | −3.466 | −4.631 to −3.007 |

Values are percentage points. [All 36 measurements](ising_coarse.csv) use 256 angles over the full circle because translations break quarter-turn symmetry for a single grid. Small changes from the earlier continuous-angle means reflect that sampling. A quarter turn permutes the nine rules. The code verifies this identity on all counts. The joint searches are invariant under the permutation, leaving **64 distinct angular positions**. Both time blocks use the same angle and the same grid rule.

## A finite Ising ladder over zoom

The two rows are Gram blocks 1–250,000 and 250,001–500,000. Each column is one sampled zoom. Fit a separate ladder to each sum and grid, then require agreement across grids. No force couples different geometries. A positive spin favors an excess and a negative spin favors a deficit. For a score $X_{bj}$ in block $b$ at zoom index $j$, give the spin array $\sigma_{bj}\in\{-1,1\}$ probability proportional to

$$
\exp\left(\tfrac12\sum_{b,j} X_{bj}\sigma_{bj}+
J_s\sum_{b,j}\sigma_{bj}\sigma_{b,j+1}+
J_b\sum_j\sigma_{1j}\sigma_{2j}\right).
$$

With open ends and dimensionless couplings $(J_s,J_b)=(0.75,0.25)$, the four possible spin pairs form a four-state chain. The between-column matrix is $T_{uv}=\exp(J_s u^\top v)$. Multiply by each column’s local field and rung weight and normalize messages in both directions. The marginal mean spin $m_{bj}$ follows from the product of forward and backward messages. This finite sum uses no spin sampling. [Transfer matrix background](https://webapps.ps.uci.edu/~cyu/p115A/LectureNotes/Lecture18/html_version/lecture18.html). The couplings are exploratory smoothing choices. There is no thermodynamic limit or critical-temperature estimate here.

For each interval of 32 steps take the trapezoidal mean of the 33 signed mean spins. The **all-grid score** takes the minimum of the 18 interval means across blocks and grids, then the maximum over the interval, common sign and cloud. This allows some disagreement within an interval. The center-only comparison uses the same eligible domain. The stricter **unanimous run** requires all 18 signs to agree at every sampled point and measures the longest run. A separate calculation sets $J_b=0$. A third sets both couplings to zero, giving $m=\tanh(X/2)$.

| Reference | Best doubling for the ladder | Ladder | Zoom coupling only | No coupling |
|---|---:|---:|---:|---:|
| [Rotation, percentage points](ising_rot_pp_summary.csv) | 0.557–1.114× | 1/64 | 1/64 | 1/64 |
| [Rotation, standardized](ising_rot_z_summary.csv) | 0.677–1.354× | 1/64 | 1/64 | 1/64 |
| [Matched labels, standardized](ising_summary.csv) | 4.088–8.175× | 597/1,000 | 607/1,000 | 637/1,000 |

All three ladder winners are deficits for E₁. In the matched comparison the observed worst mean was 0.9505 in the deficit direction and the median control maximum was 0.9607. Strong smoothing also produces large scores on the rearranged grids. The longest unanimous ladder run under matching was 102 zooms for E, against a median of 112. The rotation gap for E₁ remained negative without smoothing at **90 consecutive sampled zooms** from 0.285× to 1.957× for all grid and block pairs.

### What the ranks include

We computed all 385 scales from 1/16 to 256. A ladder uses the common contiguous domain where every block and grid for the cloud has nonzero dispersion and at least 100 mean hits under rotation or 100 observations on movable sites under matching. The common rotation domains start at 0.07595× for E and 0.25× for E₁, giving 376 and 321 zooms. The matched domains start at 1.4142× and 3.9143×, giving 241 and 194 zooms. The coarse E₁ rotation window is outside that matched domain. **The two tests answer different questions.**

Rotation scores subtract the angular mean and use either percentage points or the population standard deviation over angles as the unit. Matching uses the [original base strata and exact permutation variances](README.md#how-the-matched-test-works). Each of 999 permutations preserves prime counts within every stratum, including unoccupied sites. It assigns one common prime mask across all zooms, blocks, sums and grid choices. This preserves dependence from point reuse. Matched labels are a geometric comparison model, with no assumption that actual primes are random.

For each maximum, count every reference value at least as large, including the observation once. To account for a choice among tests, compute the smallest inclusive rank for each reference column and count columns whose minimum is at most the observed minimum. The three scores, three coupling choices and two rotation units give **2/64** for the 18 rotation searches. The nine matched searches give **675/1,000**. These ranks calibrate only the stated families. The reference columns for different null models are never paired.

## Spectral allocation on a new block

Can a few patterns learned in block one explain the shape of the zoom profile in a later block? For a fair transfer test we **remove the coupling between blocks**. Smooth each profile separately along zoom using $J_s=0.75$. Also run the analysis on the original input scores with no transformation. Center each grid column over the common zooms. Write $X,Y$ for the two resulting matrices with nine columns, divided separately by their Frobenius norms.

Fit $X=U\Sigma V^\top$ on the first block only. A rank budget $r$ gets the first $r$ columns $U_r$. This choice maximizes the share of the first block’s centered energy among real rank-$r$ orthogonal projections. Indeed, in the eigenbasis of $XX^\top$, the diagonal entries of a projector lie in $[0,1]$ and sum to $r$. The weighted sum is maximized by filling the largest eigenvalues first. Evaluate the frozen projector on the later block by

$$
A_r=\|U_r^\top Y\|_F^2.
$$

This quantity can be large even after a sign reversal. We also compute the signed inner product $\langle U_r U_r^\top X,Y\rangle_F$ and the share in the first $r$ nonconstant orthonormal cosine modes of the later block. The cosine basis is fixed and has no fitted directions. The finite zoom interval uses open ends. We make no cyclic or flat-spectrum assumption. Every reference column repeats the complete training and evaluation procedure.

| Matched labels, after zoom smoothing | Block 2 share | Control median | Upper rank | Block 3 share | Control median | Upper rank |
|---|---:|---:|---:|---:|---:|---:|
| E, first fitted mode | 74.09% | 45.43% | 39/1,000 | 66.59% | 40.35% | 106/1,000 |
| E₁, first fitted mode | 70.47% | 55.16% | 150/1,000 | 79.77% | 54.78% | 22/1,000 |
| E, first three cosine modes | 83.36% | 56.78% | 12/1,000 | 82.88% | 55.08% | 23/1,000 |
| E₁, first three cosine modes | 76.88% | 54.46% | 69/1,000 | 79.38% | 53.41% | 33/1,000 |

Block two's best transfer rank over two clouds and ranks 1 through 9 is **91/1,000** after selection. Expanding to the signed and fixed-cosine tests and both preprocessing choices gives **97/1,000** for 108 tests. The corresponding rotation ranks are 23/64 and 29/64, including both rotation units. The fixed basis captures much of the broad variation. The one- and three-dimensional results have different budgets. See [matched curves](allocation_matched.csv) and [rotation curves](allocation_rotation.csv) for equal-rank comparisons.

### A third block

After examining block two, we generated indices 500,001 through 750,000. The lead check was E with the first fitted mode. Its rank weakened to 106/1,000. We retained the original zoom domains and first-block directions, added one complete radial band for the larger third-block cloud, and redrew shared control masks for blocks one and three. The extra band changes no first-block inputs. The most unusual result in [eight third-block comparisons](holdout.csv) was E₁ with one fitted mode, **22/1,000 alone and 75/1,000 after selection**. The three fixed cosine modes for E gave 76/1,000 after selection. Without smoothing, first-mode shares in block three were 20.69% for E and 24.87% for E₁, with ranks 296 and 348 of 1,000.

The third block is disjoint. The same underlying arithmetic, first-block fit and grid labels remain in use. These ranks are descriptive and the two later blocks do not give independent probabilities to multiply. The most reproducible feature is a broad orientation deficit. A stable Gaussian-prime preference, a phase transition, and behavior outside the tested scales remain open.

## Reproduction

Use the [original dependencies](README.md#reproduction) with extended-precision long double on little-endian Linux. Keep all generated arrays. The three scripts together require several GB of RAM and disk. The full rotation pass can take several minutes. From this directory run

```bash
bash run.sh
bash run_tails.sh
bash run_ising.sh
```

The [driver](run_ising.sh) checks the ladder against exhaustive enumeration on five rungs, confirms that changing the test block leaves the training chain unchanged, verifies oblique cells against nearby lattice sites, and cross-checks SVD projections against an independent eigendecomposition. All centered first and second Gram hit counts agree with [the precision audit](audited_gram_hits.csv). The 36 selected counts, rotation means and lower ranks have a separate direct calculation. Seven block-three indices are checked at 40 decimal digits. All calculations remain finite precision.

Each table with a controls suffix includes the observation at index zero. For rotations the index $k$ gives the angle $2\pi k/256$ for the 64 representatives. In data files P means E₁. The [table verifier](check_ising.py) reconstructs all inclusive and selection-adjusted ranks from these columns. The resampling uses the same C++ library convention as the original study.

| Analysis | Observed profiles or directional details | All control maxima or scores |
|---|---|---|
| Matched Ising | [Profiles](ising_profiles.csv) · [Details](ising_details.csv) | [Controls](ising_controls.csv) |
| Rotation in points | [Profiles](ising_rot_pp_profiles.csv) · [Details](ising_rot_pp_details.csv) | [Controls](ising_rot_pp_controls.csv) |
| Standardized rotation | [Profiles](ising_rot_z_profiles.csv) · [Details](ising_rot_z_details.csv) | [Controls](ising_rot_z_controls.csv) |
| Allocation | [Matched](allocation_matched.csv) · [Rotation](allocation_rotation.csv) | [Matched controls](allocation_matched_controls.csv) · [Rotation controls](allocation_rotation_controls.csv) |
| Third block | [Profiles](holdout_profiles.csv) · [Results](holdout.csv) | [Controls](holdout_controls.csv) |
