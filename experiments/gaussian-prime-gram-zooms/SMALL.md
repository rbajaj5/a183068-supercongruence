# How often does alternation fail just beyond the threshold?

For the first prime-sum block at 1.38258276×, split hits outnumber ramified hits by **one**. The centered harmonic sign can disagree with parity, but its limiting disagreement frequency is only about $7.4981\times10^{-9}$. Each disagreement creates exactly two adjacent pairs without a sign change.

We take one interior zoom from the [first negative-margin interval](alternation.csv) of each series. These are limiting densities as the **harmonic index** grows with the rounded point cloud fixed. They give no finite waiting-time bound, independence between successive trials or guarantee of seeing an exception in a given finite scan.

| Cloud | Block | Zoom, rounded | Split primes | Gap | Disagreement density, approximate |
|---|---:|---:|---:|---:|---:|
| E | 1 | 1.10940945 | 18 | 1 | $1.64302\times10^{-32}$ |
| E | 2 | 1.05149468 | 18 | 1 | $4.40287\times10^{-34}$ |
| E | 3 | 1.02751242 | 21 | 2 | $1.23799\times10^{-34}$ |
| E₁ | 1 | 1.38258276 | 4 | 1 | $7.49810\times10^{-9}$ |
| E₁ | 2 | 1.33799957 | 4 | 1 | $7.05685\times10^{-9}$ |
| E₁ | 3 | 1.32337710 | 5 | 1 | $1.70653\times10^{-9}$ |

[Exact input weights and outward-rounded bounds](small_deviation.csv) · [Harmonic family](HECKE.md)

## Which tail matters?

Let $D_k=(-1)^k$, $r$ be the ramified hit count, $w_p$ the split hit counts, $W=\sum_p w_p$ and $g=W-r>0$. After subtracting the axis contribution,

$$
D_kB(k)=r+\sum_p w_p D_k\cos(k\phi_p).
$$

By the [joint law](HECKE.md#the-joint-law-over-harmonic-index), on either parity the negative of the oscillating sum has limiting distribution $S=\sum_p w_p\cos U_p$ for independent uniform angles. The distribution is continuous and symmetric, so the agreement probability is $\Pr(S<r)\ge1/2$.

To apply the [four-variable small-deviation theorem](https://github.com/rbajaj5/small-deviation-probability-estimates/blob/abb20d2cace3a0e7cdcb1900938440a099fa1ec4/notes/LowDimensionalSmallDeviations.md), isolate the three largest weights and group the rest together. Divide each group sum of $w_p(1+\cos U_p)$ by the largest group weight $M$. The four variables are independent, nonnegative and have means at most one. Agreement means their total is below its mean plus $\delta=r/M$. The theorem gives

$$
\Pr(S<r)\ge\min\{\delta/(1+\delta),(1-1/(4+\delta))^4\}.
$$

Here the bound ranges from 0.4185 to 0.4517, weaker than symmetry. By symmetry the rare opposite tail is $P=\Pr(\sum_p X_p<g)$ with $X_p=w_p(1+\cos U_p)$.

## An arcsine integral with a rigorous remainder

Each $X_i$ has density $1/(\pi\sqrt{x(2w_i-x)})$ on $(0,2w_i)$ by change of variables. Sort $z_i=g/(2w_i)$ in decreasing order. All six rows have $z_1\le1$ and $z_2<1$, so $x_i=g y_i$ maps the event to the full positive simplex $\sum y_i<1$. Integrating its $\prod_i y_i^{-1/2}$ factor by the beta integral gives

$$
P=C\,\mathbb E\prod_{i=1}^n(1-z_iY_i)^{-1/2},
\qquad C=\frac{(g/(2\pi))^{n/2}}{\Gamma(1+n/2)\sqrt{\prod_i w_i}},
$$

where the $n$ coordinates and remaining slack have Dirichlet parameters $(1/2,\ldots,1/2,1)$. For $z_1<1$, the product of the denominators before taking square roots is at least $1-\sum z_iY_i\ge1-z_1$. Hence $C\le P\le C/\sqrt{1-z_1}$.

For tighter bounds use rising factorials $(a)_j$. Expand each factor into its nonnegative binomial series. For total degree $d=\sum j_i$, the Dirichlet moment is $\prod_i(1/2)_{j_i}/(1+n/2)_d$. Thus the degree-$2L$ partial sum for $P/C$ is

$$
Q=\sum_{d=0}^{2L}\frac{[t^d]}{(1+n/2)_d}
\prod_i\left(\sum_{j=0}^{2L}\frac{(1/2)_j^2}{j!}(z_i t)^j\right).
$$

Every omitted term has first exponent above $L$ or remaining degree above $L$. Each binomial coefficient $(1/2)_j/j!$ is at most one. At remaining degree $h$, summing those monomials costs at most $(\sum_{i>1}z_iY_i)^h\le z_2^h$ by the multinomial theorem. Summing geometric series therefore bounds the omitted integrand by

$$
\frac{(z_1Y_1)^{L+1}+z_2^{L+1}}{(1-Y_1)(1-z_2)}.
$$

The marginal $Y_1$ is beta with parameters $1/2,(n+1)/2$. Dividing its density by $1-Y_1$ replaces the second parameter by $(n-1)/2$ and multiplies total mass by $n/(n-1)$. This proves, even for $z_1=1$,

$$
0\le P/C-Q\le\frac{n}{(n-1)(1-z_2)}
\left(z_1^{L+1}\frac{(1/2)_{L+1}}{(n/2)_{L+1}}+z_2^{L+1}\right).
$$

[The implementation](small_deviation.py) uses rational arithmetic, Machin’s formula $\pi=16\arctan(1/5)-4\arctan(1/239)$ with 60 terms and the first omitted term as alternating-series bounds, and integer square roots on a mesh of $10^{-92}$. It checks relative bracket width below $10^{-7}$ before rounding outward to 14 significant digits. The bounds condition on the computed integer histograms. They do not certify the floating-point cloud coordinates. [Independent Gauss–Jacobi quadrature](check_small.py) checks the two four-prime rows.

## Why non-flips have density exactly twice the disagreement density

A disagreement requires $\sum_p w_p(1+D_k\cos(k\phi_p))<g$. If two successive indices disagreed, the two sums together would be below $2g$. Their prime-5 terms alone contribute at least

$$
2w_5(1-|\sin(\phi_5/2)|)=2w_5/5>2g,
$$

by the cosine difference identity, $\cos\phi_5=-7/25$ and $w_5>5g$ in every row. Hence disagreements are isolated. Ties have limiting density zero by continuity. In fact each row’s largest split prime has weight below its square, so the denominator $p^{2k}$ of its cosine cannot cancel for $k\ge1$ by the [trace recurrence](HECKE.md#from-one-binomial-residue-to-every-split-prime-harmonic). Since parity flips each step, a non-flip occurs exactly when one endpoint disagrees. Counting both sides of each isolated disagreement gives density $2P$.

After the angular sweep, run `python3 small_deviation.py` and `python3 check_small.py`.
