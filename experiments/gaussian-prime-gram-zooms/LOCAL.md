# What a single local determinant remembers

At 256× the first E₁ block occupies **11,552 split prime norms**. Only 11,495 of them appear in the reduced denominator of the determinant below. Nevertheless the exact value recovers all 11,552 labels and their hit counts. Averaging over the harmonic index loses the labels but preserves the multiset of counts.

[Exact inversion and moments](local_det.py) · [All 2,310 cases](local_det.csv) · [Independent checks](check_local.py) · [Matched grids](local_summary.csv) · [Angular family](HECKE.md)

## The local polynomial

Take the log-determinant statistic from [Bajaj’s 2016 MIT 18.338 report](https://web.mit.edu/18.338/www/2016s/projects/bajaj_report.pdf) and use the two conjugate eigenvalues supplied by each split prime. The matrices here are diagonal unitary matrices. No Wigner universality result is needed.

For $p=a^2+b^2$ split, take $a>b>0$, $u_p=(a+ib)^4/p^2$ and $A_p=\mathrm{diag}(u_p,\bar u_p)$. Write $h_p$ for the total hits on the orbit, combining both conjugate sites and their associates. The inverse local polynomial for harmonic $k$ is

$$
P_{p,k}(t)=\det(I-tA_p^k)=1-2t\cos(k\phi_p)+t^2,\qquad \phi_p=4\arg(a+ib).
$$

This specializes the [Euler polynomial](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Challenge.lean#L4081) to a two-element multiset. The [Weil–Deligne definition](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Challenge.lean#L8104-L8115) reduces to this determinant at $t=p^{-s}$ for unramified data with zero monodromy and the indicated Frobenius eigenvalues. We checked these definitions at the revision on [Sutherland’s verification page](https://math.mit.edu/~drew/gln/). We use no global reciprocity result or Lean certification of this computation.

Over the Gaussian integers the two factors come from distinct degree-one primes. At 2 there is one factor $1-(-1)^kt$. An inert rational prime gives $1-t^2$ since its Gaussian norm is $p^2$ and its character is 1. We remove both types before setting $t=1$, where their factors can vanish. The split part of the hit count uses half the trace per hit. For $0\le t<1$,

$$
-\tfrac12\log\prod_p P_{p,k}(t)^{h_p}
=\sum_{m\ge1}\frac{t^m}{m}\sum_p h_p\cos(mk\phi_p).
$$

The modes here are traces of powers, distinct from coefficients of the reciprocal polynomial. The common variable $t$ and the hit multiplicities define a finite statistic. This product has no asserted global L-function interpretation.

## Exact recovery at one harmonic

At $k=1$ and $t=1$ the positive square root is rational,

$$
R=\sqrt{\prod_p P_{p,1}(1)^{h_p}}
=\prod_p\left(\frac{4ab}{p}\right)^{h_p}.
$$

Indeed $2-2\cos\phi_p=16a^2b^2/p^2$. **Every numerator prime of an individual factor is smaller than its denominator prime.** Thus for the largest occupied $p$, the exponent of $p$ in $R$ is exactly $-h_p$. Read the largest denominator prime and its exponent, recover its unique sorted representation $p=a^2+b^2$, divide out its entire contribution, and repeat. Induction proves injectivity. The empty histogram gives 1 and no nonempty histogram can give 1. The same proof works for the determinant by halving exponents.

For example $(8/5)(40/29)=64/29$. Removing $40/29$ exposes the missing 5. At the 0.840896× E₁ selection the value is $(8/5)^{11325}(24/13)^8$. Distinct locations within the same orbit, axis hits and the count at 2 remain outside the reconstruction.

The program keeps only nonzero signed prime exponents of the reduced rational and gives the decoder a lookup table for **all** candidate split primes. Of 2,310 scale and series pairs, 1,951 have nonzero split mass. Across the 3,631,964 occupied entries, cancellation hides **17,776** in 1,158 rows. All histograms round-trip exactly. A second test constructs 1,024 rational products directly from the trace formula. This is an exact arithmetic statement. A rounded logarithm has no such guarantee and exact representation can require many bits.

## Distribution, tails and loss of labels

Write $X_k=-\frac12\sum_p h_p\log P_{p,k}(1)$. By the [joint phase law](HECKE.md#the-joint-law-over-harmonic-index), a uniform index in $1,\ldots,K$ as $K\to\infty$ gives the weak limit

$$
X=\sum_p h_p V_p,\qquad V_p=-\log|1-e^{iU_p}|
$$

for independent uniform angles. Singularities form a Haar-null set. This argument proves weak convergence without claiming convergence of unbounded empirical moments. In the limiting law, integrating powers of $2\sin(U/2)$ by the beta integral and using duplication gives

$$
M(z)=\mathbb E e^{zV}=\frac{\Gamma(1-z)}{\Gamma(1-z/2)^2},\quad z<1,
\qquad \log M(z)=\sum_{j\ge2}\frac{(1-2^{1-j})\zeta(j)}j z^j,\quad |z|<1.
$$

So $X$ has mean zero, variance $\sigma^2=(\pi^2/12)\sum h_p^2$, and strictly positive third and fourth cumulants for nonempty support. In fact every cumulant of order $j\ge2$ gives the power sum $\sum h_p^j$. These recover the positive weight multiset. Take the $j$th root and let $j\to\infty$ to obtain the largest weight, divide the power sums by that weight to the $j$th power to obtain its multiplicity in the limit, subtract and iterate. Permuting prime labels leaves this marginal law unchanged.

There is also an explicit far-right tail. If the largest weight $H$ is unique, attained at $p_*$, then

$$
\Pr(X>x)\sim \frac{e^{-x/H}}{\pi}\prod_{p\ne p_*}M(h_p/H).
$$

Indeed $\Pr(V>v)=(2/\pi)\arcsin(e^{-v}/2)$ for $v\ge-\log 2$, and is 1 below that. Multiply by $e^v$ to get a bounded function tending to $1/\pi$. Condition on the other coordinates and apply dominated convergence using their finite exponential moment at $1/H$. There are 1,847 rows with a unique leader. In a tie the displayed prefactor is inapplicable. For every nonempty row the exponential rate is still $-1/H$ by Chernoff at any positive parameter below $1/H$ and the lower bound $V\ge-\log 2$ on the other modes.

## Information measured in bits

Adapt the [translated-sum construction](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/PROOF.md) to the torus of split phases. Start with three independent Haar vectors $A,B,C$. Tilt their joint density by

$$
f(A+B+C)=\exp\{\lambda X(A+B+C)/\sigma-K(\lambda)\},\qquad
K(\lambda)=\sum_p\log M(\lambda h_p/\sigma).
$$

Here addition is modulo $2\pi$ and $\lambda<\sigma/H$. Integrating any one input translates Haar measure, leaving every pair independent and uniform. Given $B=b$, the conditional density relative to the two uniform marginals is $f(A+b+C)$. Therefore

$$
I(A;C\mid B=b)=\frac{\lambda K'(\lambda)-K(\lambda)}{\log 2}\quad\text{bits}.
$$

These bits describe a constructed tilted experiment, not dependence measured among Gram points. At the chosen common tilt $\lambda=1/4$ the unit Gaussian benchmark is $1/(32\log 2)=0.0450842$ bits. Every higher-order coefficient in the information series is positive so each nonempty histogram exceeds this benchmark. Terms through degree 38 suffice since each argument is below 0.276 and the per-mode tail is bounded by $2(0.276)^{39}/((1-0.276)\log 2)$. Separate quadrature checks the normalizer and information integral.

| First E₁ block | Split norms | Limiting skewness | Excess kurtosis | Bits |
|---|---:|---:|---:|---:|
| 0.840896× | 2 | 2.41734 | 8.39999 | 0.071678 |
| 4× | 24 | 1.12639 | 1.98760 | 0.055217 |
| 16× | 204 | 0.34821 | 0.19164 | 0.047843 |
| 64× | 1,829 | 0.10605 | 0.01796 | 0.045894 |
| 256× | 11,552 | 0.03715 | 0.00241 | 0.045365 |

## What the fine-zoom signal means

![Standardized log determinant across all blocks with harmonic and matched-grid references](local_comparison.png)

At 256× in the second full-sum block, $X_1$ is **10.95 standard deviations** above the harmonic mean. The base matched-grid mean is 3,023.0, close to the observed 3,043.0. Their difference is only **0.13 matched standard deviations**. An index fixed at 1 uses the actual local angles, whereas the harmonic law averages over all indices. There is no exchangeability assumption that would make 10.95 a Gaussian significance test.

For a separate grid comparison give every candidate orbit $(a,b)$ the real weight $-\log(4ab/(a^2+b^2))$ per visit. A relabeled composite orbit keeps its own angle. Reuse the [matching design and variance](README.md#how-the-matched-test-works) with these weighted counts. Standardize only where at least 100 visits can change labels and the standard deviation exceeds $10^{-7}$. Each control shares its random grid across the two clouds, three blocks and 385 sampled zooms. The two masks below are separate sensitivity checks.

| Matching | Eligible rows | Maximum positive | Upper rank | Maximum absolute | Upper rank |
|---|---:|---:|---:|---:|---:|
| 1/4 octave and 7.5° | 1,335 | 1.921 | 700/1,000 | 3.561 | 65/1,000 |
| 1/16 octave and 3.75° | 1,132 | 2.135 | 803/1,000 | 3.045 | 429/1,000 |

In each column the rank is one plus the number of control maxima at least as large as observed among 999 draws, counting numerical ties within $10^{-10}$. Both absolute peaks are deficits in E block three near 177.14×. The upper ranks are sensitive to binning. These are exploratory comparisons after choosing the statistic. They do not show a robust preference for prime labels.

[Profiles](local_profiles.csv) · [Maxima by series](local_summary.csv) · [All combined maxima, observed draw 0](local_maxima.csv) · [Eñe products and the covariance](ENE.md)

Run the [four scripts in order](HECKE.md#reproduction) for the whole experiment. With the original arrays and shared library present, this part alone uses the following commands.

```bash
OPENBLAS_NUM_THREADS=1 python3 local_det.py
python3 check_local.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=4 python3 local_controls.py
python3 plot_local.py
```
