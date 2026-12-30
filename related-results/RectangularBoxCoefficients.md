# Elementary formulas for the content and the digits of the level polynomial

**The content $\mu$ and degree $d$ have finite formulas.** So does every
specified digit of every coefficient of $W$. The inputs are ordinary
integer box counts. A single determinant ratio gives each coefficient
modulo $p^n$ without first lifting the answers at lower precision.

> **Audited proof draft · all primes.** These are elementary formulas in the
> sense of finite sums, products, integer arithmetic, comparisons and
> determinants. They include the hypothetical higher-order case.
> The [full coefficient criterion](RectangularBoxElementaryBarrier.md)
> treats uniform elementary functions of the sides separately.
> The [conditional obstruction](RectangularBoxRationalObstruction.md)
> rules out even a finite menu of rational functions in the sides in a
> specified linear case. The [audit](RectangularBoxCoefficientAudit.md)
> covers prior work and independent checks. No priority claim is made.

Run the [calculator](../verification/related/rectangular_box_coefficients.py)
with $a,b,c,p,n$ from the repository root. Here $n$ counts digits.
Use Python 3.10 or later.

```sh
python3 verification/related/rectangular_box_coefficients.py 1 2 4 7 8 --samples
python3 verification/related/verify_rectangular_box_coefficients.py
```

## 1. An exact formula for the content

Fix a prime $p$ and divide the three positive starting sides by their
largest common power of $p$ to obtain $x,y,z$. Set $D=xyz(x+y+z)$ and
$P(i)=P(ix,iy,iz)$, the ordinary number of plane partitions in that box.
For positive integers $i$ form the rational samples

```math
b_i=\frac{P(pi)-P(i)^p}{D\,i^4 P(i)^p}.
\tag{1}
```

For $p\ge5$ put $K=(p-3)/2$. Then

```math
\boxed{\displaystyle
\mu=\min_{1\le i\le K} v_p(b_i)
=\min_{1\le i\le K}
\{v_p(P(pi)-P(i)^p)-p v_p(P(i))\}-v_p(D).}
\tag{2}
```

For example, at $p=7$ only the scales 1 and 2 are needed. If $p=2,3$
the [earlier theorem](RectangularBoxLevelLaw.md) gives
$(\mu,W)=(2,1),(4,1)$ respectively. At a zero side both differences
vanish. The level normalization requires positive sides.

Let $I_m(T)$ be the Lagrange polynomial for samples (1) on the squares,

```math
I_m(T)=\sum_{i=1}^{m} b_i
\prod_{\substack{1\le j\le m\\j\ne i}}\frac{T-j^2}{i^2-j^2}.
\tag{3}
```

Then $d$ is the largest $j$ with $v_p([T^j]I_K)=\mu$. In particular,
when $d=0$ the full answer is exactly $W=1$. This includes both classical
Wolstenholme primes, 16,843 and 2,124,679. When $p\ge11$,
$p^3\mid H_2$ and $v_p(H_4)=1$, with $H_j=\sum_{t=1}^{p-1}t^{-j}$,
a unit $x^2+y^2+z^2+xy+yz+zx$ gives $(\mu,d)=(6,1)$.
Other cases use the same formulas.

## 2. A single ratio for each coefficient

In Sections 2–5 take $p\ge5$. For any precision $n\ge1$ put

```math
\begin{aligned}
N&=\mu+n,\qquad
m=\max\left(\left\lfloor\frac{N-3}2\right\rfloor,N-K-3\right),\\
h_j&=p^{-\mu}[T^j]I_m(T),\qquad
C=\left\lfloor\frac{\mu-2}{2}\right\rfloor-d,\qquad
q=C(n-1).
\end{aligned}
```

Together (2)–(4) use $\max(K,m)$ distinct scales. Use zero for
out-of-range coefficients. We prove below that $h_j$
is $p$-integral and $C\ge1$. Make the $(q+1)$ by $(q+1)$ Toeplitz
matrix $L$ with $L_{ij}=h_{d+i-j}$ for $0\le i,j\le q$.
For $0\le\ell\lt d$, replace **row zero** by $(h_{\ell-j})_{j=0}^q$
to get $L_\ell$. Then

```math
\boxed{\displaystyle
[T^\ell]W \equiv \frac{\det L_\ell}{\det L}\pmod {p^n}.}
\tag{4}
```

The denominator is a unit. The leading coefficient is 1. For an
individual digit in position $n-1$, take the least nonnegative residue
of (4) modulo $p^n$ and divide by $p^{n-1}$ with integer rounding down.
In particular when $d=1$, the root is the **negative** of the ratio
for $\ell=0$ modulo $p^n$.

This is an exact representation of the full coefficient by its compatible
residues. Equivalently the ratios converge to the coefficient in
$\mathbb Q_p$. The dimension and sample count can grow with $n$.
Neither taking the limit nor recovering infinitely many digits is a
finite elementary operation.

The sample command above evaluates (2) directly and gives $\mu=4$,
$d=0$, $W=1$. The explicit sample route builds factorial tables through
$p\max(K,m)(x+y+z)$ at most, which can be expensive. Without the sample
flag, the calculator uses the harmonic shortcut in the constant cases
and the original $G$ in the determinant formula otherwise. The proof
below applies equally to $G$, which has the same coefficient bound and
the same monic polynomial.

## 3. Recovering the level polynomial from ordinary counts

Use the [level law](RectangularBoxLevelLaw.md) with the primitive sides
$x,y,z$. It constructs $G(T)=\sum g_jT^j=p^\mu V(T)W(T)$, where $V$
is a unit in the ring of restricted power series over $\mathbb Z_p$.
Such series have coefficients tending to zero $p$-adically. Here

```math
D i^4 G(i^2)=\log\left(P(pi)/P(i)^p\right),\qquad
\mu\le p-1,\quad d=\deg W\le K-1.
```

Remove the logarithm by introducing

```math
B(T)=\frac{\exp(D T^2G(T))-1}{D T^2}
=\sum_{s\ge1}\frac{D^{s-1}T^{2(s-1)}G(T)^s}{s!}.
\tag{5}
```

The expression at zero is defined by the series. As $G$ is divisible
by $p^4$ and $v_p(s!)\le s-1$, the multiplier $B/G$ belongs to
$1+p\mathbb Z_p\langle T\rangle$. Thus $B$ has the **same**
$\mu,d,W$. The quotient of counts lies in $1+p^2\mathbb Z_p$ and
exponentiation recovers it, so $B(i^2)=b_i$ exactly.

The reduction of $p^{-\mu}B$ is a nonzero scalar times the monic
polynomial $W\bmod p$, of degree $d\lt K$. The first $K$ positive squares
are distinct modulo $p$. They cannot all be zeros. Hence (2), and
interpolation at these nodes recovers the degree as stated. In fact
$W\bmod p$ is the reduction of $p^{-\mu} I_K$ divided by its leading
coefficient **after reduction**.

## 4. Why that many samples suffice

Put $f(j)=\min(2j+4,j+K+3)$. Both $g_j$ and $[T^j]B$ have valuation
at least $f(j)$. For $G$, recall that the $k$th summand of
[the level series](RectangularBoxLevelLaw.md#3-two-coefficients-that-bound-the-degree)
has degree at most $k-1$. At $k\le K$ its order is at least $2k+2$.
At $k=K+1$ it is at least $p$. For $k=K+1+i$ with $i\ge1$,
$k(2k+1)\lt p^{i+1}$, first by $(p+1)(p+2)/2\lt p^2$ and then since each
successive ratio is less than $p$. Thus
$v_p(k)+\lfloor\log_p(2k+1)\rfloor\le i$.
The harmonic weight is divisible by $p$, so this summand has order
at least $2k+1-i=p+i$. These bounds give $f(j)$.

For (5), write $j=\sum j_a+2(s-1)$ with $s$ indices $j_a$.
If $s\lt p$ and all $j_a+1\le K$, the bound
$\sum(2j_a+4)=2j+4$ applies. Otherwise
$\sum\min(j_a+1,K)\ge K$. Using
$f(j_a)=j_a+3+\min(j_a+1,K)$ and $v_p(s!)\le s-1$ gives a bound
of $j+K+3$. This proves the assertion for $B$.

The chosen $m$ has $f(m)\ge N$ and $m\ge1$. Reduce $B$ modulo
$\prod_{i=1}^m(T-i^2)$. Remainders of monomials have integral
coefficients because the divisor is monic. Taking remainders term by
term converges, and terms of degree at least $m$ contribute zero
modulo $p^N$. The result has degree below $m$ and takes the prescribed
values, hence equals $I_m$. Therefore $I_m\equiv B\bmod p^N$
coefficientwise. This works even if two squares coincide modulo $p$.
Perform the Lagrange operations over the rationals or retain enough
extra digits to pay for the denominators.

## 5. Proof of the determinant formula

Write $H=p^{-\mu}I_m$. Its reduction modulo $p$ has degree $d$.
We need a bound on coefficients above $d$. Since $d\lt K$ and
$f(d)\le\mu$, we have $2d+4\le\mu$, so $C\ge1$. Put
$t=d+C=\lfloor(\mu-2)/2\rfloor$. Then $f(t+1)\ge\mu+2$,
using $\mu\le p-1=2K+2$. The bound increases by at least one per step.
For $i>0$ this gives

```math
v_p(h_{d+i})\ge\lceil i/C\rceil .
\tag{6}
```

Indeed for $i\le C$ use the reduction degree. For $i>C$ use
$f(d+i)-\mu\ge i-C+1$ if $d+i\lt m$, and otherwise the coefficient is zero.
For the former case $I_m$ retains the bound because $f(d+i)\lt N$.

Modulo $p$, $L$ is upper triangular with unit diagonal $h_d$.
Solve $Lu=e_0$ over $\mathbb Z_p$, with $e_0$ the first coordinate
vector. By cofactors, $v_p(u_j)\ge\lceil j/C\rceil$. Indeed delete row
zero and column $j$. In each determinant product the sum of row indices
minus column indices is $j$. Entry $(a,b)$ has order at least
$\max(0,(a-b)/C)$ by (6), so each product has the claimed order.

Put $U(T)=\sum_{j=0}^q u_j T^j$. The coefficients of $HU$ from degree
$d$ through $d+q$ are exactly $1,0,\ldots,0$. For $i>q$ each summand
$h_{d+i-j}u_j$ has order at least $\lceil i/C\rceil\ge n$.
Thus $HU$ is monic of degree $d$ modulo $p^n$. It is a multiple of $W$
there since $H\equiv p^{-\mu}B\bmod p^n$ and restricted series become
polynomials at finite precision. A monic degree-$d$ multiple of a monic
degree-$d$ polynomial equals that polynomial even over this residue
ring. Taking the coefficient of degree $\ell$ and expanding the
row-replaced determinant proves (4). Repeated roots cause no exception.

## 6. What ordinary samples alone cannot decide

No fixed finite list of evaluations can determine the entire prepared
polynomial for arbitrary restricted series, even with the growth bounds
above. For sample points $t_i\in\mathbb Z_p$ choose an integral $a$ distinct
from them and compare $p^6(T-a)$ with
$p^6(T-a)+p^b\prod_i(T-t_i)$ for sufficiently large $b$.
Both satisfy the coefficient bound, have the same sampled values and
have degree one after normalization, yet only the first vanishes at $a$.
This illustrates a limitation of sampling general series. It is not
an impossibility proof for the box family. The
[separate conditional theorem](RectangularBoxRationalObstruction.md)
concerns that family itself.
