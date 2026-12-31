# How stable is the angular sign under resampling?

At 0.840896×, the centered prime-sum sign in block one alternates at **every harmonic step**. Yet refreshing 1% of its independent inputs flips it with probability **0.5%**. These operations differ. Advancing the harmonic index reverses the ramified sign and rotates every phase. Resampling replaces each selected input by an independent copy.

## Product noise and the first level

Use the [limiting angular law](HECKE.md#the-joint-law-over-harmonic-index) at a fixed zoom, in count units. Write $X_0=rD$ for a fair sign $D$ and $X_i=h_i\cos U_i$ for independent uniform phases, independent of $D$. Let

$$
Y=\sum_i X_i,\quad V=\mathbb E Y^2>0,\quad f=\mathrm{sign}Y.
$$

Omit zero weights. Ties have probability zero and symmetry gives $\mathbb E f=0$. Decompose $f=\sum_S f_S$ orthogonally by coordinate subsets, each term centered in each of its coordinates. Put $W_j=\sum_{|S|=j}\mathbb E f_S^2$. These masses sum to 1. Since $Y$ belongs to the first level, Cauchy–Schwarz bounds $\mathbb E|Y|=\langle f,Y\rangle$ by $\sqrt{W_1V}$. Hölder gives $V^3\le(\mathbb E|Y|)^2\mathbb E Y^4$. With the [angular excess kurtosis](HECKE.md#a-criterion-for-a-gaussian-limit) $\gamma\le0$,

$$
W_1\ge\frac{(\mathbb E|Y|)^2}{V}\ge\frac{V^2}{\mathbb E Y^4}
=\frac{1}{3+\gamma}\ge\frac13.
$$

Refresh each whole coordinate independently with probability $\varepsilon$. A shared term survives in the covariance exactly when all its coordinates are retained. Thus

$$
\mathbb E[ff']=\sum_{j\ge1}W_j(1-\varepsilon)^j\ge(1-\varepsilon)/3.
$$

There is also a uniform small-noise estimate. Draw two independent copies $a_i,b_i$ of each input. Choose between them with independent fair signs $s_i$, then flip each selector with probability $\varepsilon$. This realizes the refresh coupling. Conditional on the copies, the output is the sign of $\sum_i(a_i+b_i)+\sum_i(a_i-b_i)s_i$. Drop zero coefficients and handle constant outputs directly. [Peres, Theorem 1.1](https://arxiv.org/pdf/math/0412377) and averaging give

$$
\Pr(f\ne f')\le2\sqrt{\varepsilon},\qquad 0\le\varepsilon\le1/2.
$$

## Prime-sum measurements

[Simulated flip frequencies](angular_noise.csv) use 16,384 independent pairs per row and nested refresh masks across probabilities. Columns show percentages. The Gaussian comparison is $100\arccos(1-\varepsilon)/\pi$ for a jointly normal pair with the same correlation as $Y,Y'$.

| Zoom | Block 1, 1% | Block 3, 1% | Block 1, 10% | Block 3, 10% |
|---|---:|---:|---:|---:|
| 0.840896× | 0.53 | 0.40 | 4.79 | 4.71 |
| 2× | 0.90 | 0.77 | 7.67 | 7.61 |
| 16× | 3.05 | 3.25 | 14.03 | 14.36 |
| 256× | 4.49 | 4.28 | 14.23 | 14.43 |
| Gaussian comparison | 4.51 | 4.51 | 14.36 | 14.36 |

At the first zoom, $r>\sum_i h_i$ in both blocks, so $f=D$ and the exact flip probability is $\varepsilon/2$. The CSV includes Monte Carlo standard errors.

## Two different arithmetic filters

**Freeze the magnitudes.** Conditional on $|X_i|$, the signs are independent fair bits and the threshold is odd under simultaneous reversal. For almost every choice of magnitudes, its Walsh coefficients vanish in every even degree by pairing opposite inputs. The [integral Walsh stability polynomial](../../related-results/BlackNoiseWalshCongruences.md) therefore satisfies

$$
\mathcal N(\pi^n)-\pi\mathcal N(\pi^{n-1})\equiv0\pmod{\pi^{3n-2}}
$$

for every Gaussian prime $\pi$ and $n\ge1$. Refreshing whole phases also changes magnitudes, so the odd-degree argument does not transfer directly.

**Refresh whole coordinates.** Remove the first-level projection from $Y^3$. Writing $v_i=\mathbb E X_i^2$, expansion leaves two orthogonal parts

$$
G_2=3\sum_{i\ne j}(X_i^2-v_i)X_j,\qquad
G_3=6\sum_{i<j<k} X_iX_jX_k.
$$

Distinct supports are orthogonal by centering. Reversed ordered pairs in $G_2$ are orthogonal by symmetry. Set $d_i=2v_i$, $T=\sum_i d_i$. Since $X_0^2$ is constant and $\mathrm{Var}(X_i^2)=d_i^2/8$ for split inputs, the scaled energies $A_j=16\mathbb E G_j^2$ are integers

$$
A_2=9\sum_{i>0}d_i^2(T-d_i),\qquad A_3=72\sum_{i<j<k}d_id_jd_k.
$$

At retention probability $z$, the residual covariance times 16 is $P(z)=A_2z^2+A_3z^3$. Exactly,

$$
P(\pi^n)-\pi^2P(\pi^{n-1})=A_3\pi^{3n-1}(\pi-1).
$$

Since $\pi-1$ is a unit at $\pi$, the valuation is $3n-1+v_\pi(A_3)$ when $A_3\ne0$. Otherwise the difference vanishes. The [energy table](angular_chaos.csv) gives $A_2/(A_2+A_3)$ of 99.9996% at 0.840896× and 0.0215% at 256× for block one of E₁.

[Tests](test_angular_noise.py) use finite quadrature and exact Gaussian arithmetic. [Tsirelson’s black noise](https://arxiv.org/abs/math/0301237) concerns a scaling-limit noise with trivial first chaos. Removing one observable’s first projection establishes no such property. The sign itself retains at least one third of its energy at level one.
