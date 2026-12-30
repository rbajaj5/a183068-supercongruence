# Exact valuations for every rectangular box

How many powers of $p$ divide the difference when we dilate a box by $p$
and raise the old count to the $p$th power? Three quantities determine
the answer. The starting count contributes $p^r v_p(P_0)$, the geometry
contributes $v_p(abc(a+b+c))$, and a normalized logarithm supplies the
remaining exponent. At 2 this last calculation removes two powers from
$4r$. At 16,843 and 2,124,679 it adds one.

> **Audited proof draft · dyadic complete.** The [fourth-power congruence](RectangularBoxFourthPower.md)
> has prior proofs. [Epstein](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L31-L44)
> also gives a shape-dependent bound for $p\ge5$. This note extends the
> [exact result at 3](RectangularBoxesAt3.md) to an exact rule at every
> prime. The rule has a finite calculation for possible higher-order
> exceptions. It does not assume that a list of exceptional primes is
> complete. See the [independent audit and source comparison](RectangularBoxValuationAudit.md).
> No priority claim is made.

Run the [calculator](../verification/related/rectangular_box_valuations.py)
or [checks](../verification/related/verify_rectangular_box_valuations.py)
from the repository root using Python 3.10 or later. The five inputs
are $a,b,c,p,r$, in that order.

```sh
python3 verification/related/rectangular_box_valuations.py 1 3 4 2 2
python3 verification/related/verify_rectangular_box_valuations.py
```

## The theorem

Let $P(a,b,c)$ count plane partitions in an $a\times b\times c$ box.
Fix a prime $p$, a level $r\ge1$ and positive integer sides. Write

```math
\begin{gathered}
P_j=P(p^ja,p^jb,p^jc),\quad U=P_r/P_{r-1}^p,\quad
\Delta=P_r-P_{r-1}^p,\\
D=abc(a+b+c),\quad E=v_p(P_0),\quad H_j=\sum_{t=1}^{p-1}t^{-j}.
\end{gathered}
```

Use $v_p(p)=1$ and $v_p(0)=+\infty$. Then

```math
\boxed{\begin{aligned}
v_p(P_r)&=p^r E,\\
v_p(U-1)&=4r+v_p(D)+\epsilon,\\
v_p(\Delta)&=4r+v_p(D)+\epsilon+p^r E.
\end{aligned}}
```

| Condition | $\epsilon$ |
| --- | ---: |
| $p=2$ | $-2$ |
| $p=3$ | $0$ |
| $p\ge5$ and $v_p(H_2)=1$ | $0$ |
| $p\ge5$ and $v_p(H_2)=2$ | $1$ |
| $p\ge5$ and $H_2\equiv0\pmod{p^3}$ | $v_p(F_N)-4$, at least 2 |

The last row uses the finite rational sum below. It retains the box and
level as inputs. We make no assertion that a prime in that row exists.
At a zero side the counts and quotient are 1, so
the valuations in order are $0,+\infty,+\infty$.

The test $H_2\bmod p^3$ uses just $p-1$ terms. For the two Wolstenholme
primes in [Booker, Hathi, Mossinghoff and Trudgian's search below $10^{11}$](https://arxiv.org/pdf/2101.11157#page=4),
the residues $H_2/p^2\bmod p$ are respectively 13,520 and 500,305.
Thus for every $p\lt10^{11}$ the first four rows suffice. The general
theorem is independent of the search.

### Computing the two inputs without constructing the counts

For each $d=p^j\le n$ with $j\ge1$ let $h_d=\lfloor n/d\rfloor$. Set

```math
B(n)=\sum_d\left(nh_d-dh_d(h_d+1)/2\right).
```

Then $E$ is the sum of $B$ at $a,b,c,a+b+c$ minus its sum at
$a+b,b+c,c+a$. Indeed $B(n)$ is the valuation of the hyperfactorial
$\prod_{t=1}^{n-1}t^{n-t}=\prod_{j=0}^{n-1}j!$, counting multiples of each $d$. A possible
$t=n$ has weight zero. The seven factors give
[MacMahon's boxed count](https://www.symmetricfunctions.com/planePartitions.htm).

For the last row of the table put

```math
\begin{aligned}
(X,Y,Z)&=p^{r-1}(a,b,c), &L&=XYZ(X+Y+Z)=p^{4(r-1)}D,\\
S_k&=\sum_{t=1}^{p-1}\frac{p-t}{t^{2k}},&
T_k&=\sum_{i=0}^{X-1}\sum_{j=0}^{Y-1}
\left((i+j+1+Z)^{2k}-(i+j+1)^{2k}\right).
\end{aligned}
```

Here $X,Y,Z$ are the sides immediately before the dilation. Define

```math
F_m=-\sum_{k=1}^m \frac{p^{2k}S_k T_k}{kL},\qquad
N=p^2XY\left(1+\lfloor\log_p(pZ+1)\rfloor\right).
```

The logarithm in $N$ is real. Equivalently, the parenthesis counts the
base-$p$ digits of $pZ+1$. **For every prime** one can use
$\epsilon=v_p(F_N)-4$. Stop earlier as soon as $F_m\not\equiv0\bmod p^m$,
using $v_p(F_m)$ in place of $v_p(F_N)$. Section 3 proves the precision
and a finite stopping bound. This is an exact algorithm, with a potentially
large worst-case bound. The calculator tests primality by trial division
and uses a linear number of modular operations in $p$ for the harmonic
test. It evaluates moments with increasing precision only if that test
is inconclusive.

### Examples

| Starting box | $p$ | $r$ | $v_p(P_r)$ | $v_p(U-1)$ | $v_p(\Delta)$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| $1\times1\times1$ | 2 | 1 | 2 | 2 | 4 |
| $1\times3\times4$ | 2 | 2 | 0 | 11 | 11 |
| $1\times1\times2$ | 3 | 1 | 3 | 4 | 7 |
| $1\times1\times1$ | 5 | 1 | 0 | 4 | 4 |
| $1\times1\times1$ | 16,843 | 1 | 0 | 5 | 5 |
| $1\times1\times1$ | 2,124,679 | 1 | 0 | 5 | 5 |

For the second row $P_0=35$ and $D=96$. The shape supplies five powers
of 2, so the answer is $8+5-2=11$. For the first row the quotient loses
two powers and the smaller count supplies them, giving $20-2^2=16$.

## 1. An exact product for one dilation

In the product $\prod_{i=1}^{pX}\prod_{j=1}^{pY}(1+pZ/(i+j-1))$,
the multiplicity of $s=i+j-1$ is $\min(s,pX,pY,pX+pY-s)$ on its support.
At $s=pt$ it is $p$ times the smaller multiplicity. Thus removing all
multiples of $p$ extracts $P_{r-1}^p$ exactly. The remaining factors
are units, so $v_p(P_r)=p\,v_p(P_{r-1})=p^rE$. Each remaining factor
is greater than 1 in the real numbers, hence $U>1$.

Use the [translated squares](RectangularBoxFourthPower.md) of side $p$.
In square $(i,j)$ indexed from zero put $h=i+j+1$. For $1\le t\lt p$
the diagonals with denominators $ph-t$ and $ph+t$ each have $p-t$ cells.
Pair them. Their product per pair is

```math
\frac{(ph+pZ)^2-t^2}{(ph)^2-t^2}
=\frac{1-p^2(h+Z)^2/t^2}{1-p^2h^2/t^2}.
```

Both entries in the last ratio lie in $1+p^2\mathbb Z_p$, including
$1+4\mathbb Z_2$ at 2. There is no sign ambiguity. Expanding their
$p$-adic logarithms gives

```math
F=\frac{\log U}{L}=-\sum_{k\ge1}\frac{p^{2k}S_kT_k}{kL}.
\tag{1}
```

The series for $\log(1+w)$ has linear term of strictly least valuation
for $v_p(w)\ge2$, since $v_p(k)\le k-1$. Its product law follows from
the formal power series identity on this convergence domain. Therefore

```math
v_p(U-1)=v_p(L)+v_p(F),\qquad
v_p(\Delta)=p^r E+v_p(U-1).
\tag{2}
```

## 2. Dividing out the shape

Let $M=X^2+Y^2+Z^2+XY+YZ+ZX$. The first two moments are

```math
T_1=L,\qquad T_2=L(M-1).
\tag{3}
```

Indeed $h$ has mean $\mu=(X+Y)/2$ and variance
$\sigma^2=(X^2+Y^2-2)/12$ over the rectangle. Reflection makes the odd
centered moments zero. The mean difference of squares is
$Z(2\mu+Z)$. The mean difference of fourth powers is this same factor
times $(\mu+Z)^2+\mu^2+6\sigma^2=M-1$.

The [falling factorial argument at 3](RectangularBoxesAt3.md#bound-the-remaining-terms)
works at every prime. For $e_k=\lfloor\log_p(2k+1)\rfloor$,

```math
p^{e_k} T_k/L \in \mathbb Z_p[X,Y,Z].
\tag{4}
```

To see this, expand $f(s)=(s+1+Z)^{2k}-(s+1)^{2k}$ in the monic basis
$s^{\underline{\ell}}=s(s-1)\cdots(s-\ell+1)$, including the constant 1.
The coefficients lie in $\mathbb Z[Z]$ and $\ell\le2k-1$. Summing a basis
element over $s=i+j$ gives

```math
\frac{(X+Y)^{\underline{\ell+2}}-X^{\underline{\ell+2}}-Y^{\underline{\ell+2}}}
{(\ell+1)(\ell+2)}.
```

At most one of the consecutive denominator factors is divisible by $p$.
Both are at most $2k+1$, so $p^{e_k}T_k$ is an integral polynomial over
$\mathbb Z_p$. It vanishes when any side is zero. At $Z=-X-Y$ the two
even-power sums coincide by reflection. These identities on the positive
integer grid in the free variables are polynomial identities. Divide
successively by $X,Y,Z,X+Y+Z$, all monic in a suitable variable, to obtain
(4). This controls even sides and sides with arbitrarily large common factors.

For computation the coefficient of $\binom{s}{\ell}$ is the $\ell$th
forward difference of $f$ at 0. Its double sum uses
$\binom{X+Y}{\ell+2}-\binom{X}{\ell+2}-\binom{Y}{\ell+2}$.
Thus each $T_k$ requires only $2k$ samples of $f$.

## 3. Why the finite expression always terminates

By (4) the $k$th term of (1), even before multiplying by the integral
$S_k$, has valuation at least

```math
2k-v_p(k)-e_k\ \ge\ k-1.
\tag{5}
```

Indeed $e_k\le1+\lfloor\log_2 k\rfloor$ and
$2\lfloor\log_2 k\rfloor\le k$. Consequently $F\equiv F_m\pmod{p^m}$
for every $m$. By positivity and the number of possible height arrays,

```math
0\lt\Delta\lt P_r\le(pZ+1)^{p^2XY}\lt p^N.
```

It follows from (2) that $v_p(F)\le v_p(\Delta)\lt N$. Therefore $F_N$
is nonzero modulo $p^N$ and the first nonzero residue at any tested
precision gives the exact answer. This handles arbitrarily deep
cancellation without assuming nonvanishing of any infinite constant.

## 4. The primes 2 and 3

At 2 every $S_k=1$. The term $k=1$ in (1) is $-4$, and $k=2$ gives
$-8(M-1)$. The bound in (5) before the last inequality is 4 at $k=3$.
For $k\ge4$ it is at least 3. Thus $F\equiv-4\bmod8$ and $v_2(F)=2$,
including the first lift, with no parity restriction.

At 3, $S_k=2+4^{-k}$ is divisible by 3 and $S_1=9/4$. The first term
is $-81/4$ and the second has valuation at least 5 by (3). For $k\ge3$,
$2k+1\lt3^{k-1}$ gives $e_k,v_3(k)\le k-2$. Adding the factor from
$S_k$ to (5) gives at least 5 again. Thus $v_3(F)=4$.

## 5. A harmonic test for all larger primes

Let $p\ge5$. Inversion permutes the nonzero residues, so
$H_j\equiv0\bmod p$ when $p-1\nmid j$ by the power sum in the finite field.
In particular $S_k=pH_{2k}-H_{2k-1}$ always lies in $p\mathbb Z_p$.
Reflection $t\mapsto p-t$ gives, for odd $j$,

```math
2H_j=-\sum_{i\ge1}\binom{j+i-1}{i}p^i H_{j+i}.
\tag{6}
```

Thus $H_j$ is divisible by $p^2$ if $j$ is odd and $p-1\nmid j+1$.
For $p\ge7$, (6) gives $H_1\equiv-pH_2/2\bmod p^4$ since
$H_3\in p^2\mathbb Z_p$ and $H_4\in p\mathbb Z_p$. At 5 this holds
modulo $p^3$. It follows that

```math
F\equiv-\frac32p^3H_2
\begin{cases}
\pmod {p^5}& p=5,\\
\pmod {p^6}& p\ge7.
\end{cases}
\tag{7}
```

Indeed $k=1$ gives $-p^2(pH_2-H_1)$. At $k=2$, (3) and $p\mid S_2$
give order at least 5, or 6 for $p\ge7$ because then $p^2\mid S_2$.
At $k=3$ we have $e_3\le1$, $v_p(3)=0$, so the order is at least 6.
For $k\ge4$, $2k+1\lt5^{k-2}$ gives $e_k,v_p(k)\le k-3$,
hence order at least 7. Since $H_2\equiv70\bmod125$ at 5, (7) proves
the two short rows for $p\ge5$ and the lower bound for the last row.

The classical Wolstenholme condition $\binom{2p}{p}\equiv2\bmod p^4$
is equivalent to $p^2\mid H_2$. In fact the logarithm of
$\binom{2p-1}{p-1}=\prod_{t=1}^{p-1}(1+p/t)$ is
$pH_1-p^2H_2/2\equiv-p^2H_2\bmod p^4$. Here $p\mid H_3$,
and $k-v_p(k)\ge4$ for $k\ge4$ at $p\ge5$. The logarithm preserves
valuation on $1+p\mathbb Z_p$ for odd $p$ by the same linear-term argument.

## 6. Two more digits if needed

For $p\ge11$, a sharper test before using the full finite sum is

```math
F\equiv-\frac32 p^3H_2+\frac{6-5M}{4}p^5H_4\pmod{p^8}.
\tag{8}
```

In (6) use $p^2\mid H_5$ and $p\mid H_6$ to obtain

```math
H_3\equiv-\frac32pH_4\pmod{p^4},\qquad
H_1\equiv-\frac p2H_2+\frac{p^3}{4}H_4\pmod{p^6}.
```

The first term of (1) therefore contributes $-3p^3H_2/2+p^5H_4/4$.
The second contributes $-5p^5H_4(M-1)/4$. At $k=3$, $p^2\mid S_3$
and $e_3=0$. For $k\ge4$ use $2k+1\lt11^{k-3}$, so both losses
in (5) are at most $k-4$. This proves (8). A nonzero residue decides
the valuation through order 7. If the residue vanishes, Section 3 still
decides the order. No step infers exactness from a vanishing residue.

**Why retain the shape in the last row?** Suppose a prime $p\ge11$
satisfied both $p^3\mid H_2$ and $v_p(H_4)=1$. Dividing (8) by $p^6$
and reducing modulo $p$ gives an affine function of $M$ with nonzero
slope $-5(H_4/p)/4$. At level 1, take $Z=p$. Then
$M\equiv(X+Y/2)^2+3Y^2/4\pmod p$ attains every residue. Indeed, for any
target $b_0$ the sets of squares and of values $b_0-3Y^2/4$ have
$(p+1)/2$ elements each, so they intersect. Choose positive representatives
for both sides, including for residue zero. Exactly one residue of $M$
then gives $v_p(F)\ge7$, and the others give $v_p(F)=6$.
At every subsequent level $M\equiv0\bmod p$. Choosing a first level
on the opposite side of this test therefore changes the correction at
the second level. This is conditional. We have no example of such a prime.
