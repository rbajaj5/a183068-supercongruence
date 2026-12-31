# What the eñe product measures

[Guide](README.md) · [Arithmetic](ARITHMETIC.md) · [Geometry](GEOMETRY.md) · [Gram experiments](../experiments/gaussian-prime-gram-zooms/ENE.md)

**Status** · Exposition and deductions from the cited formulas. The lengths use Le Blanc’s stated convention. The algebraic proofs below do not assume any global conjecture. Run `python3 verification/verify_ene_shtukas.py` from the repository root.

[A183068](../PROOF.md) asks how many digits survive a change of index. A marked graph lets us read the same difference from a power series. The useful datum is a coefficient of a logarithm. Even the full table of generic intersection lengths can miss the extra digits.

## Fix the sign first

For $H\in 1+TR[[T]]$ over a commutative ring, put

```math
g_n(H)=[T^n]\left(-T\frac{H'}{H}\right),\qquad [a]=1-aT.
```

In the [determinant convention of Pérez-Marco](https://arxiv.org/pdf/1911.09140#page=14), ordinary multiplication of series is Witt addition. Its zero is $1$. The eñe product $\star$ distributes over ordinary multiplication and satisfies $[a]\star[b]=[ab]$. Its unit is $1-T$. For $H_A=\det(I-TA)$ we get

```math
g_n(H_A)=\operatorname{tr}(A^n),\qquad
H_A\star H_B=H_{A\otimes B}.
```

Indeed the determinant lists eigenvalues with multiplicity and tensoring pairs them. These polynomial identities extend from generic matrices to all commutative rings. For arbitrary series, truncating and applying the universal coefficient formulas gives
$g_n(HK)=g_n(H)+g_n(K)$ and $g_n(H\star K)=g_n(H)g_n(K)$.
In the reciprocal convention of the [Euler product note](../related-results/JacobianCollisionEulerOrbitBridge.md), use $H^{-1}$ and the **positive** logarithmic derivative.

| Operation | Ghost at index $n$ |
| --- | --- |
| Witt Frobenius $F_dH$ | $g_{dn}(H)$ |
| Verschiebung $V_dH=H(T^d)$ | $d g_{n/d}(H)$ if $d\mid n$, otherwise zero |
| Ordinary power $H^d$ | $d g_n(H)$ |
| Eñe power $H^{\star d}$ | $g_n(H)^d$ |

For $H=(1-T)^2$, the first ghosts of $F_2H$ and $H^{\star 2}$ are 2 and 4. The latter happens to equal the first ghost of $H^2$ here. For $H=(1-T)^3$ the three answers are 3, 9 and 6, respectively. Ghosts determine the series over torsion-free rings by coefficient recursion. Over $\mathbb F_p$, the distinct series $1-T^p$ and $1$ have identical ghosts.

## A graph that records the difference

Use [Le Blanc's framed Λ-shtuka, Definition 1.2 and §1.2](https://hexagonmath.org/pdf/2612.03103v1#page=2). For $H\in 1+T\mathbb Z[[T]]$, on $\operatorname{Spec}\mathbb Z[[T,Y]]$ mark the graph $Y=1-H(T)$ with equation $d_H=H(T)/(1-Y)-1$. The power map $\psi_m$ raises both $T$ and $1-Y$ to the $m$th power. In the generator $d_H$ of the graph ideal the rational comparison is $\psi_m^*d_H/d_H$. The cocycle follows by cancellation. On the graph this ratio may have a pole, so restrict the **pulled-back equation** $\psi_m^*d_H$ instead. This gives $D_m(H)-1$ where

```math
D_m(H)=\frac{H(T^m)}{H(T)^m},\qquad
D_{mn}(H)=D_m(H)^n D_n(H)(T^m).
```

Fix a prime $p$, write $m=up^r$ with $p\nmid u$, and set $a_m=g_m(H)$. In $\mathbb Q_p[[T]]$ take the formal logarithm. Then

```math
\boxed{c_{p,m}(H)=u[T^m]\frac{\log D_p(H)}p
=\begin{cases}
a_u & r=0,\\
(a_{up^r}-a_{up^{r-1}})/p^r & r\ge1.
\end{cases}}
```

This follows by substituting $\log H=-\sum_{n\ge1}a_nT^n/n$. For $H$ over $\mathbb Z_p$, one has $D_p(H)\equiv1\pmod p$. In $p^{-1}\log(1+pX)$ the coefficients are integral since $v_p(k)\le k-1$ for $k\ge1$, including $p=2$.

The [Euler exponents in the collision and Bala notes](../related-results/JacobianCollisionEulerOrbitBridge.md) give an independent check. With $H=Z_a^{-1}=\prod_{d\ge1}(1-T^d)^{b_d}$ we have

```math
c_{p,up^r}=\sum_{d\mid u}d b_{dp^r},\qquad
u b_{up^r}=\sum_{d\mid u}\mu(u/d)c_{p,dp^r}.
```

The first equality follows from $a_m=\sum_{d\mid m}d b_d$ by cancelling all divisors with smaller $p$-part. The second is Möbius inversion. For integer $h\ge1$, divisibility of **all** adjacent differences by $p^{hr}$ at this prime is equivalent to divisibility of every $c_{p,up^r}$ by $p^{(h-1)r}$ for $r\ge1$. Since $u$ is a unit at $p$, the same criterion holds with $b_{up^r}$ in place of $c_{p,up^r}$. For a single $u$, cancellation in the divisor sum can hide smaller valuations. The [cyclotomic framing note](../related-results/CyclotomicRationalFramingTower.md) uses the opposite sign, $\Lambda_p=-p^{-1}\log D_p$.

## Where eñe enters the geometry

At one prime, define the reciprocal Artin–Hasse exponential and the [distinguished graph factors of §2.4](https://hexagonmath.org/pdf/2612.03103v1#page=15) by

```math
P_p(T)=\exp\left(-\sum_{j\ge0}\frac{T^{p^j}}{p^j}\right)
=\prod_{p\nmid k}(1-T^k)^{\mu(k)/k},\qquad
E_{p,up^r}(T)=P_p(T^{up^r})^{1/u}.
```

Taking logarithms proves the product formula by the divisor sum of $\mu$. Its exponents lie in $\mathbb Z_p$, so binomial expansion gives integral coefficients by continuity from nonnegative integer powers. The same argument covers $1/u$. Pulling the graph of $P_p$ back by $\psi_m$ gives $(1-Y)^{p^r}=E_{p,m}(T)$ after removing a unit, since $u$ is invertible.

The ghosts of $E_{p,up^r}$ equal $p^r$ at indices $up^j$ for $j\ge r$ and vanish elsewhere. Consequently for $H\in 1+T\mathbb Z_p[[T]]$ we have

```math
H=\prod_{m\ge1}E_{p,m}^{c_{p,m}(H)}.
```

Each coefficient uses finitely many factors. On the ray $u,up,up^2,\ldots$, equality of ghosts follows by telescoping the adjacent differences. Conversely this gives an integral realization of any $p$-integral ghost sequence satisfying the ordinary $p^r$ congruences.

For $m=up^r$ and $n=vp^s$ with $p\nmid uv$, multiplying the two ghost functions gives

```math
E_{p,m}\star E_{p,n}=E_{p,\operatorname{lcm}(m,n)}^{I_p(m,n)},
\qquad I_p(m,n)=\mathbf{1}_{u=v} p^{\min(r,s)}.
```

The exponent is an **ordinary** power. For example $E_{2,12}\star E_{2,24}=E_{2,24}^4$, while $E_{2,12}\star E_{2,20}=1$.
[Theorems 1.4 and 2.5 of the preprint](https://hexagonmath.org/pdf/2612.03103v1#page=4) identify these constants with generic intersection lengths of pullbacks of a normalized graph $H=1-T+O(T^2)$. On the diagonal the author uses the special-fibre multiplicity by convention. This construction applies $\star$ to the **labels** and takes their graph. Tensoring the two graph ideals instead adds Cartier divisors.

The factors $E_{p,u}$ for $p\nmid u$ are orthogonal idempotents. Multiplying by one keeps only the ghosts whose prime-to-$p$ part is $u$. A shift $F_d$ with $d=p^k w$ and $p\nmid w$ sends this projector to $E_{p,u/w}$ if $w\mid u$ and to $1$ otherwise, by inspection of its support. In particular, $F_p$ preserves every such projector.

The table also gives a multiplication rule for the normalized differences. Along a fixed ray put $x_j=g_{up^j}(H)$, $y_j=g_{up^j}(K)$ and abbreviate $c_j=c_{p,up^j}$. For $r\ge1$,

```math
c_r(H\star K)=y_{r-1}c_r(H)+x_{r-1}c_r(K)+p^r c_r(H)c_r(K).
```

These are the three contributions with $\max(i,j)=r$ in the table. Equivalently, expand $x_ry_r-x_{r-1}y_{r-1}$. Two integral ghost sequences satisfying the $p^{hr}$ bound for integer $h\ge1$ therefore retain that bound under eñe multiplication. The two linear terms explain why the exponents need not add. Multiplication by the unit already preserves every defect exactly.

## Why the proof of A183068 still matters

Given the integer sequence $a_n$ in [the proof](../PROOF.md), take $H=\exp(-\sum_{n\ge1}a_nT^n/n)$. Its coefficients are rational and integral at each prime by the ordinary congruences and the realization above, hence integers. Normalize the label by replacing it with $H(T)\cdot(1-T)^{1-a_1}$. This adds the same constant to every ghost and preserves all adjacent differences. For A183068 the normalizing factor is $(1-T)^{-25}$. The stronger congruence gives $p^r\mid c_{p,up^r}$ for $r\ge1$. For instance $c_{2,2}=(3246-26)/2=1610$.

The two normalized labels $1-T$ and $(1-T)(1-T^p)$ have the same incidence table. Their ghost differences at $1\to p$ are $0$ and $p$. The second fails quadratic divisibility. The table alone therefore cannot prove the improvement. The coefficient of the displacement logarithm retains what these lengths forget.

## Two other tests of the dictionary

* In [Langlands-Local-Information](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/PROOF.md), $H(T)=\prod_{j=0}^{n-1}(1-p^{-j}T)$ has ghosts $\sum_{j=0}^{n-1}p^{-jk}$ at $k$. Evaluating $H(p^{-1})$ gives the density of invertible matrices. For $n=p=2$ that density is $3/8$ and the conditional information is $\log_2(8/3)$ bits. This evaluation uses a rational determinant. Its coefficients need not be integral at $p$.
* In the [Gram covariance calculation](../experiments/gaussian-prime-gram-zooms/LAGS.md), the order at $T=1$ of the eñe product gives $4C_0$. For $d>0$, restrict the second tensor action to the eigenspace of eigenvalue 1 of the product action. For that restriction $L$, the polynomial $\det(I-TL)$ has $d$th ghost $4C_d$. One split hit of norm 5 in each row gives $C_1=-7/50$, impossible as a root multiplicity.

The [projector and grammar tests](../experiments/gaussian-prime-gram-zooms/ENE.md) give further examples. The [geometry chapter](GEOMETRY.md) explains what would be needed to compare with other meanings of shtuka. The calculations above use no global claim from the framed-shtuka preprint.
