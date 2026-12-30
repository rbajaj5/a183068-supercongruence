# A closed valuation formula in the iteration number

**Fix the prime and the starting box once.** Even if the prime has
arbitrarily deep Wolstenholme cancellation, a single polynomial controls
the valuation at every level. Its degree is at most $(p-5)/2$ for
$p\ge5$. Its roots give a finite sum of minima and corrections at isolated
levels. No simple-root or nonvanishing hypothesis is required.

> **Audited proof draft · dyadic complete.** This is a closed form in the
> level with fixed $p$-adic parameters. Those parameters can be computed
> to any prescribed precision. There is no claim that they have elementary
> expressions in the sides and $p$, or that a higher-order prime exists.
> The [valuation theorem](RectangularBoxValuations.md) supplies the
> logarithmic expansion and the ordinary cases. The [audit](RectangularBoxLevelAudit.md)
> describes prior work, including the classical preparation theorem.
> No priority claim is made.

Run the [level calculator](../verification/related/rectangular_box_levels.py)
and [checker](../verification/related/verify_rectangular_box_levels.py)
from the repository root with Python 3.10 or later. The inputs are three
sides, a prime and one or more levels.

```sh
python3 verification/related/rectangular_box_levels.py 1 3 4 2 1 2 3
python3 verification/related/verify_rectangular_box_levels.py
```

## 1. The formula

Let $P_j=P(p^ja,p^jb,p^jc)$ count plane partitions in a box. For positive
integer sides and a prime $p$ put

```math
D=abc(a+b+c),\qquad E=v_p(P_0),\qquad
w=\min(v_p(a),v_p(b),v_p(c)),\qquad (x,y,z)=p^{-w}(a,b,c).
```

Call $(x,y,z)$ primitive at $p$. For $r\ge1$ set $s=r-1+w$,
$U_r=P_r/P_{r-1}^p$ and $\Delta_r=P_r-P_{r-1}^p$. Use $v_p(p)=1$ and
$v_p(0)=+\infty$, extending the valuation to algebraic elements.

**Theorem.** For $p\ge5$ there are an integer $\mu\le p-1$ and a monic
polynomial $W\in\mathbb Z_p[T]$ of degree $d\le(p-5)/2$, determined by
$p,x,y,z$ alone. Write its roots, with multiplicities, as
$\alpha_1,\ldots,\alpha_d$. Then

```math
\boxed{\begin{aligned}
v_p(U_r-1)
 &=4(r-1)+v_p(D)+\mu+\sum_{i=1}^d v_p(p^{2s}-\alpha_i),\\
v_p(\Delta_r)&=p^r E+v_p(U_r-1).
\end{aligned}}
\tag{1}
```

One can equivalently use $v_p(W(p^{2s}))$ for the sum. At 2 and 3 take
$W=1$ and $\mu=2,4$ respectively. A zero side gives $P_j=U_r=1$ and
both differences vanish. The starting order $E$ is given by a
[finite floor sum](RectangularBoxValuations.md#computing-the-two-inputs-without-constructing-the-counts).

### A formula using only real minima and isolated corrections

Put $\lambda_i=v_p(\alpha_i)$. If $\lambda_i=2n_i$ for a nonnegative
integer $n_i$, define $\eta_i=v_p(1-\alpha_i/p^{2n_i})$. Otherwise
omit that index from the second sum. The last sum in (1) is exactly

```math
\sum_i \min(2s,\lambda_i)
 +\sum_{i:\,\lambda_i=2n_i}\eta_i\,\mathbf 1_{\{s=n_i\}}.
\tag{2}
```

Indeed unequal valuations give their minimum. At a tie factor out
$p^{2s}$. A zero root contributes $2s$ at every level. No root can equal
$p^{2n}$ for an integer $n\ge0$, by positivity of the count difference
for the primitive starting box at level $n+1$. Thus the corrections are
finite. At most $d$ distinct levels need any correction beyond the minima.

For example, at $p=2$ the box $(1,3,4)$ has $D=96$, $P_0=35$ and
$v_2(\Delta_r)=4r+3$. At both 16,843 and 2,124,679 the polynomial is
constant and $\mu=5$, for every primitive box.

## 2. Interpolate the dilation

We recall the [one-step proof](RectangularBoxValuations.md#1-an-exact-product-for-one-dilation).
For pre-dilation sides $X,Y,Z$ put $L=XYZ(X+Y+Z)$ and

```math
\begin{aligned}
H_j&=\sum_{t=1}^{p-1}t^{-j},\quad S_k=pH_{2k}-H_{2k-1},\quad
c_k=-p^{2k}S_k/k,\\
T_k&=\sum_{i=0}^{X-1}\sum_{j=0}^{Y-1}
\left((i+j+1+Z)^{2k}-(i+j+1)^{2k}\right),\quad R_k=T_k/L .
\end{aligned}
```

For $U=P(pX,pY,pZ)/P(X,Y,Z)^p$ the paired cell product gives

```math
F(X,Y,Z)=\frac{\log U}{L}=\sum_{k\ge1} c_k R_k(X,Y,Z).
\tag{3}
```

The product is greater than 1 over the reals and in $1+p^2\mathbb Z_p$
locally. Thus $v_p(U-1)=v_p(L)+v_p(F)$, including at 2. Also
$v_p(P_j)=p^j E$. At level $r$ we have $(X,Y,Z)=p^s(x,y,z)$ and
$L=p^{4(r-1)}D$. The factor $w$ enters the argument of $W$ only once.

Here is a polynomial version of (3). For even $n\ge4$ write

```math
A_n(X,Y,Z)=
\frac{(X+Y+Z)^n-(X+Y)^n-(X+Z)^n-(Y+Z)^n+X^n+Y^n+Z^n}{XYZ(X+Y+Z)}.
```

The numerator vanishes on all four linear factors in the denominator.
Monic division shows $A_n\in\mathbb Z[X,Y,Z]$ even at residue classes
where the displayed denominator vanishes. It is homogeneous of degree
$n-4$, and strictly positive on positive sides because the numerator
contains precisely the multinomial terms involving all three variables.

Let $B_k(q)$ be the even polynomial with constant term zero satisfying
$B_k(q+1)-2B_k(q)+B_k(q-1)=q^{2k}$. The second difference on even
monomials is triangular with leading coefficient $n(n-1)$ in degree
$n-2$, so $B_k$ exists uniquely. Its leading term is
$q^{2k+2}/((2k+2)(2k+1))$. Double telescoping over the rectangle gives

```math
R_k=\sum_{j=0}^{k-1} [q^{2j+4}]B_k(q)\, A_{2j+4}.
\tag{4}
```

In fact the sum of $(i+j+1)^{2k}$ is
$B_k(X+Y)-B_k(X)-B_k(Y)+B_k(0)$. Subtract this from the version translated
by $Z$ to get the numerator in (4) before division by $L$.

Set $R_k^*(T)$ equal to the right side of (4) evaluated at $x,y,z$
with the $j$th term multiplied by $T^j$. Define the restricted series

```math
G(T)=\sum_{k\ge1} c_k R_k^*(T)=\sum_{j\ge0} g_j T^j,\qquad
G(p^{2s})=F(p^s x,p^s y,p^s z).
\tag{5}
```

The [moment bound](RectangularBoxValuations.md#2-dividing-out-the-shape)
says $p^{e_k}R_k$ is integral coefficientwise for
$e_k=\lfloor\log_p(2k+1)\rfloor$. Grouping by homogeneous degree preserves
the bound. Thus every coefficient of $c_kR_k^*$ has valuation at least
$2k-v_p(k)-e_k\ge k-1$. This proves convergence in the algebra of
restricted series, where coefficients tend to zero $p$-adically.
Modulo $p^m$ only $k\le m$ is needed, uniformly in the level.

## 3. Two coefficients that bound the degree

Assume $p\ge5$ and put $K=(p-3)/2$, $J=K-1$. We prove that some
$g_j$ for $j\le J$ has valuation at most $p-1$, while every $g_j$
with $j>J$ has valuation at least $p$.

### Prime-dependent factors

First $p\mid S_k$ for all $k$ by the finite-field sum for the odd
exponent. We need the sharper congruences

```math
S_K\equiv -p^2/4\pmod{p^3},\qquad
S_{K-1}\equiv p^2/12\pmod{p^3}\quad(p\ge7\text{ for the second}).
\tag{6}
```

For $e=2$ or $4$ with $p\gt e+1$, put $u=t^{p-1}$. Since $u\equiv1\bmod p$,

```math
t^{-(p-1-e)}=t^e/u\equiv ((e+1)t^e-t^{ep})/e\pmod{p^2}.
```

Choose a unit $b$ with $b^e\not\equiv1\bmod p$. Permuting the residues by
$b$ does not change their $ep$th powers modulo $p^2$ when representatives
are reduced, by the binomial theorem. Consequently
$(b^{ep}-1)\sum t^{ep}\equiv0\bmod p^2$, so the sum vanishes.
The ordinary sums of squares and fourth powers are $p/6$ and $-p/30$
modulo $p^2$ in their respective ranges. We obtain
$H_{p-3}\equiv p/4$ and $H_{p-5}\equiv-p/24$ modulo $p^2$.

By [reflection of odd powers](RectangularBoxValuations.md#5-a-harmonic-test-for-all-larger-primes),
$H_{2k-1}\equiv-(2k-1)pH_{2k}/2\bmod p^3$, since $H_{2k+1}$
is zero modulo $p$. Hence $S_k\equiv(2k+1)pH_{2k}/2\bmod p^3$,
which proves (6). It also gives $p^2\mid S_{K+1}$ since $2(K+1)+1=p$.

For $k\le K$ the moment has integral coefficients since $2k+1\lt p$.
At $k=K+1$ we can lose one power in the moment but still have order at
least $(p-1)+2-1=p$. For $k=K+1+i$ with $i\ge1$, we have
$2k+1=p+2i\lt p^{i+1}$, so $e_k,v_p(k)\le i$. Adding $v_p(S_k)\ge1$
gives order at least $p$ again. Thus all terms with $k>K$ vanish
coefficientwise modulo $p^p$. By (6) the last two retained weights
$c_K,c_{K-1}$ have orders $p-1,p-3$, respectively, when present.

### Primitive shapes

We claim that $A_{p-1}(x,y,z)$ or $A_{p-3}(x,y,z)$ is a unit at
$p\ge7$. At 5, $A_4=12$ suffices. Work modulo $p$ and consider the four
entries $x,y,z,-x-y-z$. The numerator of $A_n$ is the sum of their $n$th
powers minus half the sum of the $n$th powers of all six pair sums.
The denominator is minus their product. This proves permutation
symmetry as a polynomial identity. At least two entries are units.

- If all four are units, the numerator for $n=p-1$ reduces to 4 minus
  the number of nonzero sums among $x+y,x+z,y+z$. This lies between 1
  and 4.
- If precisely two are units, permute to $(x,0,0,-x)$. The coefficient of
  $YZ$ in the numerator gives $A_n(x,0,0)=n(n-1)x^{n-4}$. Use $n=p-1$.
- With three units $x,y,u=-x-y$ and the remaining entry zero, the linear
  term in $Z$ gives
  $A_n(x,y,0)=n(x^{n-1}+y^{n-1}+u^{n-1})/(xyu)$.
  At $n=p-1$ the sum is $1/x+1/y+1/u$. If this vanishes, the sum at
  $n=p-3$ is $1/x^3+1/y^3+1/u^3=3/(xyu)$, a unit.

The leading coefficient of $R_K^*$ is $A_{p-1}/((p-1)(p-2))$.
If this is a unit, $v_p(g_J)=p-1$ since all later terms are deeper.
Otherwise use the leading coefficient of $R_{K-1}^*$ in degree $J-1$.
It is a unit, and all later terms have order at least $p-1$, so
$v_p(g_{J-1})=p-3$. This proves the claim without assuming that the
constant coefficient of $G$ is nonzero.

## 4. From a series to a single polynomial

Continue to assume $p\ge5$. Let $\mu=\min_j v_p(g_j)$ and
$d=\max\{j:v_p(g_j)=\mu\}$.
Section 3 gives $\mu\le p-1$, $d\le J$ and determines both from
$G\bmod p^p$. In particular these two integers require only the finite
polynomial $\sum_{k=1}^K c_k R_k^*(T)$ modulo $p^p$.
The normalized series $p^{-\mu}G$ reduces to a nonzero
polynomial of degree $d$. [Weierstrass preparation on the closed unit
disc](https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf#page=59)
gives $G=p^\mu V W$ with $W$ monic of degree $d$ over $\mathbb Z_p$
and $V$ a restricted series reducing to a nonzero constant.

Here is the construction used by the calculator. Start modulo $p$ with
$V$ the leading coefficient and $W$ the monic reduction. Given the
factorization modulo $p^m$, divide the residual
$(p^{-\mu}G-VW)/p^m$ modulo $p$ by the monic reduction of $W$ to get
$QW+R$, with $\deg R\lt d$ or $R=0$. Add $p^m Q$ to $V$ and
$p^m R/(V\bmod p)$ to $W$. The new factorization holds modulo $p^{m+1}$.
These finite polynomial operations converge coefficientwise in the
restricted series algebra. The corrections have norm at most $p^{-m}$,
and the fixed leading coefficient keeps $W$ monic of degree $d$.
Thus all coefficients of $W$ can be computed to any prescribed precision.

On the whole closed disc $V$ has valuation zero. Factoring $W$ over
$\overline{\mathbb Q}_p$ gives (1) and (2), including repeated roots
and roots outside $\mathbb Q_p$. This also explains the use of the
**largest** index at minimum valuation.

### Eventual slope

By (4) and (5), $g_j=A_{2j+4}(x,y,z)\,\gamma_j(p)$, where

```math
\gamma_j(p)=\sum_{k\ge j+1}c_k[q^{2j+4}]B_k(q).
```

The scalar series converges by applying (5) to the unit box and dividing
by its nonzero $A_{2j+4}$. Positivity of that factor for every positive
box makes the first nonzero index $j_*$ independent of the shape.
It is the multiplicity of the zero root of $W$, possibly zero.
By (2), $v_p(U_r-1)$ is eventually affine in $r$ with slope $4+2j_*$
between 4 and $p-1$ for $p\ge5$. For the count difference subtract
$p^r E$ first. At 2 and 3 the slope is 4. A nonzero residue certifies
$\gamma_0(p)\ne0$. A vanishing residue at finite precision cannot certify
$\gamma_0(p)=0$. The formula does not require deciding in advance
whether $W$ has a zero root.

## 5. What a higher-order prime would change

Here “higher-order” means $p^3\mid H_2$ for $p\ge7$. This is equivalent
to $\binom{2p-1}{p-1}\equiv1\bmod p^5$, a condition
[McIntosh conjectured never occurs](https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7144.pdf#page=7).
Indeed the binomial logarithm is $-p^2H_2\bmod p^5$ by reflection,
$p^2\mid H_3$ and $p\mid H_4$. The [previous proof](RectangularBoxValuations.md#5-a-harmonic-test-for-all-larger-primes)
gives $\mu=4,d=0$ for $v_p(H_2)=1$ and $\mu=5,d=0$ for
$v_p(H_2)=2$. Its congruences hold coefficientwise by the moment bounds.

For $p\ge11$ suppose $p^3\mid H_2$ and $v_p(H_4)=1$. Write
$M=x^2+y^2+z^2+xy+yz+zx$. By [the two-term congruence](RectangularBoxValuations.md#6-two-more-digits-if-needed),

```math
G(T)/p^6\equiv-\frac{3H_2}{2p^3}+
\frac{(6-5MT)H_4}{4p}\pmod{p^2}.
```

If $M$ is a unit, $\mu=6$ and $W(T)=T-\alpha$. Hence

```math
v_p(\Delta_r)=p^r E+4r+v_p(D)+2+v_p(p^{2s}-\alpha).
```

The root satisfies $\alpha\equiv(6-6H_2/(p^2H_4))/(5M)\bmod p$.
There is at most one level with a correction beyond the minimum in (2).
If $M$ is divisible by $p$ or further harmonic sums vanish, Sections
1–4 still apply.

### A one-root formula for all shapes when the fourth sum has order one

One can also fix the first two pre-dilation sides $X,Y$ and vary $Z$.
Put $B=Z(Z+X+Y)$. The reflection $Z\mapsto-X-Y-Z$ preserves $R_k$
by reflection of the rectangle. An invariant polynomial in $Z$ is
a polynomial in $B$ by subtracting successive leading even powers of
the monic quadratic. This preserves coefficientwise integrality of
$p^{e_k}R_k$. The leading term of $T_k$ in $Z$ is $XY Z^{2k}$, so
$R_k$ is monic of degree $k-1$ in $B$.

In fact (3) as a series in $B$ has content and preparation degree

```math
\mu_B=\min_{1\le k\le K}v_p(c_k),\qquad
d_B=\max\{k-1:1\le k\le K,\ v_p(c_k)=\mu_B\}.
```

The leading coefficient at the last minimizing index survives modulo
$p$ after normalization, by monicity and the tail bound of Section 3.
Both numbers depend only on $p$. Indeed $R_1=1$ and
$R_2=B+X^2+XY+Y^2-1$. Under the two hypotheses above the coefficient
of $B$ in $F/p^6$ is $-5H_4/(4p)$ modulo $p$, a unit, and higher
powers vanish modulo $p$. This yields one root $\beta_p(X,Y)$ independent of
$Z$ and the exact identity

```math
v_p(\Delta_r)=p^rE+4r+v_p(D)+2+
v_p\left(Z(Z+X+Y)-\beta_p(X,Y)\right).
```

This last polynomial fixes $X,Y$ at the given step. The polynomial
in (1) is fixed across the entire iteration sequence.

## Using the formula

An evaluation of the polynomial modulo $p^m$ that is nonzero determines
the exact valuation. If the residue is zero, lift to higher precision.
The [finite bound](RectangularBoxValuations.md#3-why-the-finite-expression-always-terminates)
guarantees termination at every requested level. The degree bound is
uniform. No claim is made that one can list all the breakpoints from
a prescribed number of digits. The calculator evaluates the polynomial
directly, without finding its roots, and uses the known constant cases
as shortcuts. The [checker](RectangularBoxLevelAudit.md#computational-audit)
tests nonconstant polynomials by subtracting a fixed value from actual
box series. No higher-order prime was needed or produced.
