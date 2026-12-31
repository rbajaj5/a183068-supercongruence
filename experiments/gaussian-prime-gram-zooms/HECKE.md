# A Gaussian-prime family with an exactly alternating component

At 0.840896× the first prime-sum sample hits just four prime norms. A constant accounts for the axis, one term alternates, and two terms oscillate. The alternating term is larger than both oscillations together. **The centered sign must flip at every harmonic index**, however far we continue the sequence. At 256× the same construction changes sign 1,998 times in the first 4,096 steps.

[Eñe products and covariance](ENE.md) · [Local determinants and information](LOCAL.md) · [Supercongruence proof](CM_REFINEMENT.md) · [Rare failures](SMALL.md) · [Resampling](NOISE.md) · [Grid study](README.md) · [Reproduction](#reproduction)

At a single harmonic the [exact split determinant](LOCAL.md) recovers every occupied split prime and its multiplicity. Across harmonic indices the limiting one-point distribution recovers the multiset of multiplicities but loses their prime labels. A separate [small-deviation calculation](SMALL.md) bounds the frequency of the first possible exceptions to alternation.

![Variance from the ramified prime and empirical flip frequencies as the zoom increases](angular_family.png)

## Choose a family before choosing a matrix ensemble

The [MathOverflow discussion of Katz–Sarnak](https://mathoverflow.net/questions/303861/what-is-the-katz-sarnak-philosophy) suggests specifying the family, normalization and statistic first. The motivating question about [alternation and randomness](https://mathoverflow.net/questions/191353/algorithm-interpolating-between-alternation-and-randomness) suggests tracking the sign at successive indices.

Use the angular Gaussian Hecke characters

$$
\Xi_k((z))=(z/\bar z)^{2k}=e^{4ik\arg z},\qquad k=1,2,\ldots.
$$

Multiplication by a Gaussian unit leaves this value unchanged. [Rudnick and Waxman](https://arxiv.org/abs/1705.07498) study the distribution of Gaussian prime angles. [Waxman, §1.2](https://arxiv.org/abs/1905.10362) studies the corresponding family of L-functions, including a symplectic prediction for the low zeros and a restricted-support density result. Our statistic concerns weighted **local character values**. It does not estimate an L-function zero density or assign the Gram clouds a random matrix symmetry class.

For each sampled point, round the scaled complex value to a Gaussian integer on the original centered grid. At prime hits sum the real parts of $\Xi_k$ at the **rounded sites**. At $k=0$ this recovers the ordinary hit count. Equal counts at conjugate sites are unnecessary. For a fixed scale $s$ let $a_s$ count axis hits, $r_s$ count the four associates of $1+i$, and $h_{sp}$ count all points landing on a site of split rational prime norm $p$. Pick either Gaussian prime $\pi_p$ above $p$ and put $\phi_p=4\arg\pi_p$. The sum is exactly

$$
A_s(k)=a_s+(-1)^k r_s+\sum_p h_{sp}\cos(k\phi_p).
$$

We vary $k$ with the cloud held fixed. Advancing $k$ is different from advancing the Gram index or rotating the point cloud.

## An exact threshold across all intermediate zooms

Let $B_s(k)=A_s(k)-a_s$. If $r_s>\sum_p h_{sp}$ then $(-1)^k B_s(k)>0$ for every $k$. At equality with positive split mass the inequality is still strict for $k\ge1$, since no split phase is a root of unity. If $r_s<\sum_p h_{sp}$, both signs occur on each parity by the density argument below. All-zero weights give no sign.

At $s=2^{-1/4}$ the first E₁ block gives [counts by norm](decomposition.csv)

$$
A_s(k)=323+49{,}768(-1)^k+11{,}325\cos(k\phi_5)+8\cos(k\phi_{13}).
$$

Here $\cos\phi_5=-7/25$ and $\cos\phi_{13}=-119/169$. The centered sign has a margin of at least **38,435**. It is enough to know the two cosines to generate every later harmonic by the cosine recurrence.

We swept every nearest-cell transition from 1/16× to 256× for the six Gram series, including the new third block. The following ranges give the first uninterrupted interval of strictly positive margin. Endpoints are rounded for display.

| Sum | Block 1 | Block 2 | Block 3 |
|---|---:|---:|---:|
| E | 0.093633–1.109370 | 0.077197–1.051416 | 0.073118–1.027507 |
| E₁ | 0.212228–1.382583 | 0.179230–1.338000 | 0.192405–1.323377 |

The [complete interval list](alternation.csv) records short reversals and ties near the boundary. For example, the first E₁ block briefly regains positive margin near 1.3825846×. The sweep processes **714,769,689 point transitions**, counting a simultaneous change of two coordinates of a single point once. Different points with the same quotient are grouped before testing the margin. The per-series event count is repeated in that series’ rows. The data are extended-precision sums rounded to binary64. The breakpoints use binary64 quotients, without interval certification. All 2,310 margins at the 385 sampled scales agree with the separate histogram calculation. No range beyond 256× is inferred.

## The joint law over harmonic index

For any fixed finite collection of clouds and zooms take $k$ uniformly from $1,\ldots,K$ and let $K$ tend to infinity. Then jointly

$$
B_s\ \overset{\rm law}{=}\ r_s D+\sum_p h_{sp}\cos U_p,
$$

where $D$ is a fair sign and the $U_p$ are independent uniform angles, also independent of $D$. Use the **same** sign and phases at all zooms. This independence holds in the limiting distribution over the harmonic index. The time sequence is deterministic.

**Proof.** Put $u_p=(\pi_p/\bar\pi_p)^2$. A relation $(-1)^e\prod_p u_p^{n_p}=1$ with $e=0,1$ would have valuation $2n_p$ at $\pi_p$. Unique factorization forces every $n_p=0$, followed by $e=0$. Hence the average of each nonconstant character over $k$ tends to zero by a geometric sum. Approximation by trigonometric polynomials gives the product law, including uniform phase distribution separately on each parity. This argument holds for any fixed finite set of split primes. It provides no uniform convergence rate as the number of primes increases.

For integer lag $\ell$, the limiting covariance of $B_s(k)$ and $B_t(k+\ell)$ is

$$
C_\ell(s,t)=(-1)^\ell r_s r_t+\tfrac12\sum_p h_{sp} h_{tp}\cos(\ell\phi_p).
$$

At lag zero this gives the matrix $C_0=rr^\top+HH^\top/2$. Its variances are $V_s=r_s^2+\tfrac12\sum_p h_{sp}^2$. The centered sign flips, lag correlations, covariance shares and the original rotation gaps are different statistics. For example, $1+i$ accounts for 97.48% of the harmonic variance at the first selected E₁ zoom and about 79% of its earlier rotation deficit.

### A criterion for a Gaussian limit

For $V_s>0$ the excess kurtosis of the harmonic law is

$$
\gamma_s=-\frac{2r_s^4+(3/8)\sum_p h_{sp}^4}{V_s^2}.
$$

This follows by adding fourth cumulants of a fair sign and independent cosines, whose second and fourth moments are $1/2$ and $3/8$. Along any sequence of such **limiting laws**, the following are equivalent.

1. $B_s/\sqrt{V_s}$ tends in distribution to a standard Gaussian.
2. $\gamma_s\to0$.
3. $\max(r_s,\max_p h_{sp})/\sqrt{V_s}\to0$.

The sum of fourth powers is bounded below by the fourth power of the largest coefficient, and above by that coefficient squared times $2V_s$. This proves equivalence of 2 and 3. Bounded independent summands then satisfy Lindeberg’s condition, proving 1. Conversely the normalized moment generating function is bounded by $\exp(t^2/2)$, using $\cosh x\le e^{x^2/2}$ and $\mathbb E e^{x\cos U}=\sum_{j\ge0}(x^2/4)^j/(j!)^2\le e^{x^2/4}$. Uniform integrability gives convergence of fourth moments and hence 2.

This is an if-and-only-if criterion. We have not proved that an unbounded zoom sequence of the Gram data satisfies it. Small excess kurtosis by itself does not imply independence across consecutive indices.

| First E₁ block | Alternating variance share | Lag-one correlation | Excess kurtosis | Actual flips in 4,096 pairs |
|---|---:|---:|---:|---:|
| 0.840896× | 97.476% | −0.98183 | −1.90128 | 4,096 |
| 4× | 17.736% | −0.26863 | −0.30311 | 2,416 |
| 16× | 2.017% | −0.02333 | −0.03367 | 2,110 |
| 256× | 0.00726% | +0.04798 | −0.00043 | 1,998 |

[Limiting moments at every sampled zoom](angular_clouds.csv) · [Finite harmonic paths at seven zooms](angular_flips.csv). The Gaussian benchmark in the latter file is $\arccos(\rho)/\pi$ for a bivariate normal pair. The actual flip counts use direct trigonometric evaluation on $k=1,\ldots,4097$.

## Spectral allocation without Ising smoothing

For $C_0$ on the 385 zooms the optimal real rank-$d$ projector captures the sum of the top $d$ eigenvalues divided by the trace. Projecting a later covariance onto the first block’s directions uses $\mathrm{tr}(P_1 C)/\mathrm{tr}(C)$. The [allocation table](angular_allocation.csv) includes three choices of weighting.

| Block-one projector applied to block three | E share | E₁ share |
|---|---:|---:|
| Rank 2, centered | 98.93% | 96.85% |
| Rank 2, split primes only | 98.88% | 96.86% |
| Rank 2, equal-variance split profiles at 2× and above | 85.34% | 77.39% |
| Rank 4, same equal-variance profiles | 95.57% | 93.06% |

The first two variants use count fractions, with each zoom sampled once. The last uses the correlation matrix of split contributions over 225 common zooms from 2× through 256×. In all three blocks, reaching 95% with optimal directions requires four modes for E and five for E₁ in that last comparison. The high raw shares reflect zoom weighting and the common geometry. This calculation uses no matched-grid null. It measures dimension, without claiming an unusual preference for actual prime labels.

## From one binomial residue to every split-prime harmonic

Write $p=a^2+b^2$ with $a\equiv1\pmod4$, and let $T_k=2\mathrm{Re}((a+bi)^{4k})$. Put $m=(p-1)/4$ and $R_1=(-4)^{-m}\binom{2m}{m}$. [Coster and van Hamme, Example 1](https://ir.cwi.nl/pub/1600/1600D.pdf#page=3) give the unit-root congruence used in the [all-level refinement](CM_REFINEMENT.md). Taking fourth powers gives the first of the following two residues. The conjugate fourth power vanishes modulo $p^2$ in the chosen embedding.

$$
T_1\equiv R_1^4\pmod{p^2},\qquad
T_1=2p^2-16a^2b^2\equiv 2p^2\pmod{64}.
$$

The last step uses even $b$. Since $|T_1|\le2p^2$, these two congruences determine the integer uniquely. They have coprime moduli with product $64p^2$. Now $T_0=2$ and

$$
T_{k+1}=T_1 T_k-p^4 T_{k-1},\qquad \cos(k\phi_p)=T_k/(2p^{2k}).
$$

Thus the binomial residues and the measured orbit weights determine the complete lag covariance family. For $p=5$ the recovered trace is $-14$, and for $p=13$ it is $-238$. We checked this construction against all 4,097 directly evaluated values at the selected E₁ zoom and checked 609 individual first traces against integer Gaussian arithmetic.

## Reproduction

For the congruences alone, run `python3 verify_cm.py` and `python3 euler_check.py` with the standard library. For all data, keep the arrays generated by the [original](README.md) and [Ising](ISING.md) scripts. From this directory run

```bash
bash run.sh
bash run_tails.sh
bash run_ising.sh
bash run_angular.sh
```

The [last script](run_angular.sh) rebuilds the congruence checks, interval sweep, moments, sign diagnostics, figures, [noise results](NOISE.md), [rare tails](SMALL.md), and [local determinant and matched-grid comparisons](LOCAL.md). The first three steps are unnecessary if their intermediate arrays are still present. The CSVs use P for E₁ and leave undefined ratios blank. The claims here concern these finite samples or the stated harmonic-index limits. No priority claim is made.
