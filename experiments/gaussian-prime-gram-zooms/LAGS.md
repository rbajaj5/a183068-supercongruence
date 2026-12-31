# The eñe covariance identity at every harmonic lag

One polynomial per pair of zooms suffices. Its degree gives four times the zero-lag covariance. Its logarithmic derivative gives four times **every positive-lag covariance**, and reciprocity supplies the negative lags. The construction retains the action of the second matrix on a distinguished eigenspace of the tensor product.

For these clouds a single exact covariance also determines the overlaps of the prime counts at any absolute lag of at least eight. For a self-pair the threshold drops to seven. Both thresholds are sharp for the class of histograms with the stated count budget.

[Proof](#the-identity) · [Recovery and counterexamples](#what-one-exact-lag-determines) · [Numerical tests](#numerical-tests) · [Reproduction](#reproduction) · [Audit prompt](GROK_LAGS.md) · [Original identity](ENE.md)

## The identity

A row $s$ specifies a cloud, Gram block and zoom. As in the [angular study](HECKE.md), let $r_s$ count hits at the associates of $1+i$, and $h_{sp}$ count hits at all Gaussian primes of split rational norm $p$. Put $u_p=(\pi_p/\overline{\pi_p})^2=\exp(i\phi_p)$ for a Gaussian prime over $p$. Either conjugate works. Subtract the constant axis count to obtain

$$
B_s(k)=(-1)^k r_s+\sum_p h_{sp}\cos(k\phi_p),\qquad
C_d(s,t)=\lim_{K\to\infty}\frac1K\sum_{k=1}^K B_s(k) B_t(k+d).
$$

The index $k$ runs over **harmonics**, with the sampled clouds held fixed. Extend the cosine formula to all integer indices. A finite change at the endpoint does not affect the limit. Each centered sequence has mean zero by the geometric-sum formula.

Let $M_s$ be diagonal with $2r_s$ copies of $-1$ and $h_{sp}$ copies each of $u_p,u_p^{-1}$. Then $2B_s(k)=\mathrm{tr}(M_s^k)$. Write $D_s(T)=\det(I-TM_s)$, so the [split determinant](LOCAL.md) gains the factor $(1+T)^{2r_s}$. Use the convention $[a]=1-aT$ and $[a]\star[b]=[ab]$. By [Pérez-Marco, Theorem 7.1](https://arxiv.org/pdf/1911.09140#page=14), or just by listing eigenvalue pairs,

$$
D_s\star D_t=\det(I-TU),\qquad U=M_s\otimes M_t.
$$

Let $V=\ker(U-I)$ and $L=(I\otimes M_t)|_V$. This restriction exists because the two operators commute. Define $Q_{st}(T)=\det(I-TL)$, with empty determinant 1. **For every integer $d$**,

$$
\boxed{4C_d(s,t)=\mathrm{tr}(L^d)
=4(-1)^d r_s r_t+2\sum_p h_{sp}h_{tp}\cos(d\phi_p).}
$$

**Proof.** The unaveraged product $4B_s(k)B_t(k+d)$ is the trace of $U^k(I\otimes M_t)^d$. The Cesàro mean of $U^k$ tends to the projection onto $V$, since a unit-modulus eigenvalue contributes 1 if equal to 1 and tends to zero in the mean otherwise. This proves the trace formula. Unique factorization in $\mathbb Z[i]$ gives valuation $2$ at $\pi_p$ for $u_p$, $-2$ for its inverse and zero for the other split primes and $-1$. Thus the only surviving pairs are ramified signs paired across rows, with total multiplicity $4r_sr_t$, or inverse phases at the same prime, with multiplicity $h_{sp}h_{tp}$ in each direction. Explicitly,

$$
Q_{st}(T)=(1+T)^{4r_sr_t}
\prod_p (1-u_p T)^{h_{sp}h_{tp}}(1-u_p^{-1}T)^{h_{sp}h_{tp}}.
$$

For $d=0$, $4C_0=\deg Q_{st}=\mathrm{ord}_{T=1}(D_s\star D_t)$. For $d\ge1$ the coefficient of $T^d$ in $-TQ_{st}'/Q_{st}$ is $4C_d$. These coefficients are the Witt ghosts. For negative $d$ use $L^{-1}$, which has the same multiset of eigenvalues here. This proves evenness in $d$ and symmetry in $s,t$. Set all $r$ to zero to obtain the split-only version. Divide by $N_sN_t$ for covariance of count fractions.

**Why retain the second action?** A root multiplicity alone is nonnegative. With a single split hit of norm 5 in each row, $C_1=-7/50$. The ordinary eñe product at harmonics 1 and 2 has order zero at 1. Projecting the common index first and then taking a trace preserves the lag. Multiplying two different harmonic indices first and taking their root order would answer the distinct question in [the original note](ENE.md#a-root-multiplicity-equals-the-grid-covariance).

## What one exact lag determines

Take $N=250000$ and nonnegative integer counts with $r_s+\sum_p h_{sp}\le N$ in each row. The next statement concerns the **centered count covariance**, including the ramified term. It assumes an exact rational value, not a rounded CSV entry. Put $d=|\ell|>0$, $w_p=h_{sp}h_{tp}$, $R=r_sr_t$ and $T_{p,d}=\pi_p^{4d}+\overline{\pi_p}^{4d}$. Then

$$
4C_\ell=4(-1)^dR+\sum_p w_p\frac{T_{p,d}}{p^{2d}}.
$$

Reduction at $\pi_p$ shows that $T_{p,d}$ is a unit modulo $p$. For any split $p$ this gives

$$
w_p\equiv (p^{2d}\cdot4C_\ell)\,T_{p,d}^{-1}\pmod{p^{2d}},
$$

where the scaled rational has denominator coprime to $p$. When $5^{2d}>N^2$ the residue is the entire weight. Each positive overlap leaves $p$ in the reduced denominator of $4C_\ell$ and no other primes occur there. Subtracting all recovered split terms gives $R$. This proves recovery at **every $d\ge8$**. It recovers the products, without separating the two histograms. For a self-pair square roots recover the counts.

At lag 7 take two synthetic rows supported only at the ramified orbit and 5. In the order $(r,h_5)$ use $(60319,156250)$ and $(92567,78125)$. Both obey the budget. The split product equals $2\cdot5^{14}$ and $60319\cdot92567=5583548873=\Re((2+i)^{28})$. Hence $C_7=0$ exactly, the same as for two empty rows.

**Improvement for a self-pair.** At lag 7 every split prime except 5 is already decoded. Suppose two remaining solutions $(r,h)$ and $(r',h')$ differ, with $h'>h$. Write $A=5583548873$. Equality implies

$$
h'^2-h^2=m5^{14},\qquad 2(r'^2-r^2)=mA,\qquad 1\le m\le10.
$$

Since $A$ is odd, $m$ is even. A difference of squares cannot equal 2 modulo 4. Applying this first to $h$ and then to $r$ forces $4\mid m$ and then $8\mid m$. The sole candidate 8 gives $h'+r'\ge\sqrt{8\cdot5^{14}}+\sqrt{4A}>N$. This proves uniqueness, even when 5 is absent from the reduced denominator. At lag 6 the distinct self-pairs from rows $(23506,15625)$ and $(20592,46875)$ both give $1137189465/2$. These sharpness examples concern the abstract count budget, with no claim that the clouds attain them.

[The exact checker](lag_recovery.py) verifies both collisions and 369 recoveries. For example, it reads the first E₁ block at $2^{-1/4}$ and $1$, forms a single exact $C_8$ and recovers $R=2707030824$, $w_5=258923475$ and $w_{13}=1128$. Norm 17 occurs only in the second row and is invisible in this cross-covariance.

## Numerical tests

![First-block autocorrelation profiles with and without the ramified contribution](lag_profile.png)

Each of the three 250,000-point blocks contributes 385 rows for E and 385 for E₁. The zoom with index $j$ is $2^{(j-128)/32}$ for $j=0,\ldots,384$. The [histograms](lag_counts.xz) contain 3,631,964 nonzero split counts at 88,998 distinct norms across 2,310 rows. The rounded cells are the original centered square grid. [The builder](lag_inputs.py) uses a direct sieve on the squared norms of the rounded coordinates and checks every row's split count, number of split norms and ramified count against [the previous results](angular_clouds.csv).

We evaluated all $2310^2=5336100$ ordered pairs per lag, including every cross-zoom and cross-block combination. The 16 lags were $0,1,2,3,4,5,6,7,8,12,16,31,64,127,256,1024$. This gives **85,377,600 comparisons** for each of the centered and split-only formulas. Symmetry makes many redundant. These comparisons test implementations and are not independent observations. Negative lags are covered by the proof, conjugation checks on all phases and exact signed examples.

* The tensor calculation matches the exact rational real and imaginary parts of inverse eigenvalues. It uses repeated squaring in extended precision for the two surviving phases and accumulates their traces in double precision. It avoids expanding the tensor.
* The real calculation uses the cosine of $4d\,\mathrm{atan2}(b,a)$, weighting one histogram before taking the inner product in reverse prime order. Both methods use the same integer histograms and add the analytic ramified term. The [kernel](lag_kernel.cpp) visits 48 output rows at a time.
* A [separate recurrence](check_lag_tables.py) checks all 36,960 auto rows and 18,480 same-zoom E versus E₁ rows. [Rational tests](test_lag_factors.py) enumerate eigenvalue pairs without a prime-label join. They check 6,318 projected comparisons across 39 signed lags, as well as 1,215 identities before averaging, which detect the sign of the shift.

At zero lag all entries agreed exactly. Across the [16 matrices per method](lag_summary.csv), the maximum absolute covariance discrepancy was below $1.052\times10^{-4}$ in count-squared units, or $1.69\times10^{-15}$ after division by $250000^2$. The maximum absolute discrepancy in **correlation** was $5.74\times10^{-14}$ or less for the centered series and $9.36\times10^{-14}$ or less for split-only. For correlation the denominator is $\sqrt{C_0(s,s)C_0(t,t)}$ in the corresponding model. Zero variance leaves a blank. There are 2,115 centered and 1,951 split-only nonconstant rows.

| First E₁ block | Centered lag 1 | Centered lag 2 | Centered lag 8 | Split-only lag 8 |
|---|---:|---:|---:|---:|
| 0.840896× | −0.98183 | +0.95348 | +0.95851 | −0.64388 |
| 4× | −0.26863 | −0.19609 | +0.22498 | +0.05789 |
| 256× | +0.04798 | +0.00430 | −0.00610 | −0.00618 |

At the first zoom, removing the ramified contribution reverses the sign of the lag-8 correlation. At 256× the first-block centered correlation **between** E and E₁ is 0.70229 at lag 0, 0.04188 at lag 1 and −0.00911 at lag 8. The [auto](lag_auto.csv) and [cross](lag_cross.csv) tables store these profiles. The remaining matrix entries can be regenerated from the factors or evaluated individually.

### Finite paths can differ from the limit

For each row with $C_0(s,s)>0$, [direct harmonic paths](lag_paths.py) compare $\sum_{k=1}^K B_s(k)B_s(k+d)/(K C_0(s,s))$ with $C_d(s,s)/C_0(s,s)$, using indices through 5,120 without wraparound. The denominator uses limiting variance, so this is not a sample Pearson coefficient. All 42 earlier sign-flip counts matched. At lag 8 the median absolute difference fell from 0.00332 at $K=256$ to 0.000406 at $K=4096$, with maximum 0.02825 at the latter length. At lag zero, even $K=4096$ left a worst relative second-moment error of 0.30438. The limiting identity gives no uniform short-prefix guarantee. See [all path errors](lag_paths.csv). None of these identities tests the preference for prime labels over matched controls.

## Reproduction

Start in this directory on Linux with Python, NumPy, SciPy, pandas, Matplotlib, mpmath and g++ with OpenMP. Use assertions. The [test runner](run_lags.sh) requires no external data download. It writes the tables and the figure locally.

```bash
python3 test_lag_factors.py
python3 lag_recovery.py
python3 check_lag_tables.py
bash run_lags.sh
```

The first three commands are optional quick checks included in the last command. To regenerate the histogram too, retain the six extended-precision arrays from the [original sequence of runs](HECKE.md#reproduction) through `run_ising.sh` and call `bash run_lags.sh --from-clouds`. Small numerical discrepancies can vary by platform. The archive starts with ASCII GRAMLG01, then two unsigned little-endian 32-bit sizes (column count and nonzero count), then signed little-endian 32-bit arrays for ramified counts, sorted representatives' larger and smaller coordinates, CSR row pointers, zero-based column indices and hit counts. Series order is gramE, laterE, thirdE, gramP, laterP, thirdP. Each contains 385 zooms in increasing order.

For a different lag use [the one-pair calculator](lag_query.py). The two integers after the series names are zoom indices. The final integer is a signed harmonic lag. The decimal output is approximate.

```bash
python3 lag_query.py gramP 120 gramP 128 -8
python3 lag_query.py gramE 384 gramP 384 1024
python3 lag_query.py gramP 120 gramP 128 1000000000000000039 --digits 30
```
