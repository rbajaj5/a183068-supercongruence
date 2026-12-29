# Does the extra power of 3 carry over to rectangular boxes?

**Yes, even when all three sides differ.** Start with any box with positive
integer sides. Triple every side at each step. At step $r$, the number of
plane partitions in the larger box agrees with the **cube** of the previous
count modulo $3^{4r+1}$. For a starting box of $1\times3\times4$, the
difference has exactly $4r+1$ factors of 3 at every step.

Thanks to **AI et al. | Modern AI Research** for asking the question.

> **Proof status** · Complete draft, December 29, 2026. Independent review
> and a priority check remain open. [Enze Long's Theorem 2](https://github.com/lavidal/SolvedConjectures/blob/7a917ae17909588cffc5ceb531eeb1c167527ce0/papers/macmahon-a008793/paper.tex#L41-L59)
> gives the extra power for cubes. Our [earlier note](SymmetricBoxPlanePartitionTower.md#corollary-for-cubes-at-3)
> derives that case from a product for boxes with a square base. Here we
> calculate the exact exponent for arbitrary rectangular boxes at 3.

## A first example

In a $1\times1\times2$ box, a stack can have height 0, 1 or 2. That gives
three plane partitions. Triple each side and the $3\times3\times6$ box has
41,580 plane partitions by MacMahon's formula. At this first step we
expect at least five factors of 3. We get seven.

```math
41{,}580-3^3=41{,}553=19\cdot3^7.
```

There is a catch if we divide first. The quotient satisfies
$41{,}580/27-1=19\cdot3^4$. The extra power in this example comes from
the previous count. The two formulas below explain when this happens.

## Exact result

Let $P(a,b,c)$ count plane partitions in an $a\times b\times c$ box.
For positive integers $a,b,c$, put

```math
P_r=P(3^ra,3^rb,3^rc),\qquad D=abc(a+b+c).
```

Write $v_3$ for the exponent of 3 in a nonzero rational number.
For every $r\ge1$,

```math
v_3(P_r-P_{r-1}^3)=4r+v_3(D)+3^r v_3(P_0).
```

For the quotient the formula is

```math
v_3\left(\frac{P_r}{P_{r-1}^3}-1\right)=4r+v_3(D).
```

If $3\mid D$, the quotient already supplies the extra power.
Otherwise the side lengths modulo 3 must be a permutation of $(1,1,2)$
or $(1,2,2)$. [These residues force the starting count to be divisible by 3](#why-the-starting-count-supplies-the-missing-factor).
Hence in all cases

```math
P_r\equiv P_{r-1}^3\pmod{3^{4r+1}}.
```

| Starting box | $P_0$ | $P_1$ | $v_3(P_1/P_0^3-1)$ | $v_3(P_1-P_0^3)$ |
| --- | ---: | ---: | ---: | ---: |
| 1 × 1 × 1 | 2 | 980 | 5 | 5 |
| 1 × 1 × 2 | 3 | 41,580 | 4 | 7 |
| 1 × 1 × 3 | 4 | 572,572 | 5 | 5 |
| 1 × 3 × 4 | 35 | 217,233,856,319,480 | 5 | 5 |

For the last row $D=96$ and $P_0=35$. Since $v_3(96)=1$ and $v_3(35)=0$,
the difference has valuation **exactly** $4r+1$ for each $r\ge1$.

For the earlier $N\times N\times hN$ family, $D=N^4h(h+2)$. The quotient
misses the extra power precisely when $3\nmid N$ and $h\equiv2\pmod3$.
The first example above is the case $N=1$, $h=2$ from
[OEIS A352656](https://oeis.org/A352656).

## Proof

### Reduce to one tripling

Fix positive integers $A,B,C$. Set $L=ABC(A+B+C)$ and

```math
U=\frac{P(3A,3B,3C)}{P(A,B,C)^3}.
```

We will prove $v_3(U-1)=4+v_3(L)$. In particular $U$ is a 3-adic unit,
so $v_3(P_r)=3^r v_3(P_0)$ by induction. Taking
$(A,B,C)=3^{r-1}(a,b,c)$ gives $L=3^{4(r-1)}D$, proving the quotient
formula. Multiplying $U-1$ by $P_{r-1}^3$ then gives the difference formula.

### Remove multiples of 3

With $H(n)=\prod_{t=1}^{n-1}t^{n-t}$ and empty products equal to 1,
MacMahon's box formula reads

```math
P(A,B,C)=\frac{H(A)H(B)H(C)H(A+B+C)}{H(A+B)H(A+C)H(B+C)}.
```

Separating the multiples of 3 gives

```math
H(3n)=3^{3\binom n2}H(n)^3F(n),\qquad
F(n)=\prod_{1\le t\lt 3n,\,3\nmid t}t^{3n-t}.
```

In the box formula the quadratic exponents of 3 cancel by expansion.
The factors $H(n)^3$ give the smaller count cubed. Thus $U$ is the
same seven-factor expression with $F$ in place of $H$.

For $n\ge1$, the centered second difference of the exponents in $F$
leaves $3n\pm1$ with exponent 2 and $3n\pm2$ with exponent 1. Thus

```math
R(n)=\frac{F(n+1)F(n-1)}{F(n)^2}=(9n^2-1)^2(9n^2-4)=-4f(n),
```

where $f(n)=(1-9n^2)^2(1-9n^2/4)$. Telescoping in both indices gives

```math
\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}R(x+i+j+1)
=\frac{F(x+A+B)F(x)}{F(x+A)F(x+B)}.
```

Divide this identity at $x=C$ by the one at $x=0$. The constants $-4$
cancel, and $F(0)=1$, so

```math
U=\prod_{i=0}^{A-1}\prod_{j=0}^{B-1}
\frac{f(i+j+C+1)}{f(i+j+1)}\in1+9\mathbb Z_3.
```

### Compute the leading term

Put

```math
T_k=\sum_{i=0}^{A-1}\sum_{j=0}^{B-1}
\left((i+j+C+1)^{2k}-(i+j+1)^{2k}\right).
```

Expanding the 3-adic logarithm of the product gives

```math
\log U=-\sum_{k\ge1}\frac{9^k}{k}(2+4^{-k})T_k.
```

The average of $x=i+j+1$ is $\mu=(A+B)/2$, so
$T_1=AB(2C\mu+C^2)=L$. The first term is therefore $-81L/4$.
We show that all higher terms belong to $3^5 L\mathbb Z_3$.

For $k=2$, reflection in the rectangle makes the odd centered moments
of $x$ vanish. Its variance is $(A^2+B^2-2)/12$. Expanding
$(x+C)^4-x^4$ about $\mu$ and summing gives

```math
T_2=L(A^2+B^2+C^2+AB+AC+BC-1).
```

Its coefficient $-81(2+1/16)/2$ has valuation 5.

### Bound the remaining terms

For $k\ge3$, let $e=\lfloor\log_3(2k+1)\rfloor$. We claim that
$3^e T_k/L$ is a polynomial in $A,B,C$ with 3-integral coefficients.

Expand $(x+C+1)^{2k}-(x+1)^{2k}$ in the falling factorials
$x^{\underline{\ell}}=x(x-1)\cdots(x-\ell+1)$, with $x^{\underline{0}}=1$.
The coefficients lie in $\mathbb Z[C]$ since this basis is monic,
and $\ell\le2k-1$. Telescoping twice gives

```math
\sum_{i=0}^{A-1}\sum_{j=0}^{B-1}(i+j)^{\underline{\ell}}
=\frac{(A+B)^{\underline{\ell+2}}-A^{\underline{\ell+2}}-B^{\underline{\ell+2}}}
{(\ell+1)(\ell+2)}.
```

At most one of the two consecutive denominator factors is divisible
by 3, and both are at most $2k+1$. Thus $3^e T_k$ has 3-integral
coefficients. This polynomial vanishes when any of $A,B,C$ is zero.
It also vanishes at $C=-A-B$ since the reflection
$(i,j)\mapsto(A-1-i,B-1-j)$ exchanges the two even-power sums.
The identities hold for all positive values of the remaining variables
and hence as polynomial identities. Successive division by the monic
factors $A,B,C,A+B+C$ proves the claim.

Since $2+4^{-k}\equiv0\pmod3$, the term with index $k$, divided by $L$,
has valuation at least

```math
2k+1-v_3(k)-\lfloor\log_3(2k+1)\rfloor\ \ge\ 5.
```

Indeed $2k+1\lt3^{k-1}$ for $k\ge3$, so each subtracted term is at
most $k-2$. The bound tends to infinity. Consequently
$\log U/L$ agrees with $-81/4$ modulo $3^5$.
The 3-adic logarithm satisfies $v_3(\log(1+z))=v_3(z)$ for nonzero
$z\in3\mathbb Z_3$ because its linear term has strictly smallest
valuation. This proves $v_3(U-1)=4+v_3(L)$.

### Why the starting count supplies the missing factor

For $d=3^j$, $j\ge1$, write

```math
G_d(x)=\sum_{i=0}^{a-1}\left(
\left\lfloor\frac{x+i+b}{d}\right\rfloor-
\left\lfloor\frac{x+i}{d}\right\rfloor\right).
```

Legendre's formula applied to the factorials in
$H(n)=\prod_{i=0}^{n-1}i!$ gives

```math
v_3(P_0)=\sum_{j\ge1}\left(G_{3^j}(c)-G_{3^j}(0)\right).
```

Let $\alpha,\beta$ be the least nonnegative residues of $a,b$ modulo
$d$. Complete blocks in $a$ and $b$ contribute constants independent
of $x$. What remains counts how many of $\alpha$ consecutive residues
starting at $x$ lie in the last $\beta$ residues modulo $d$.
The minimum is $\max(0,\alpha+\beta-d)$, attained at $x=0$.
Every summand is therefore nonnegative.

At $d=3$ the triples $(1,1,2)$ and $(1,2,2)$ both give
$G_3(c)-G_3(0)=1$. By symmetry this covers all permutations.
Hence $3\mid P_0$ whenever $3\nmid D$, completing the proof.

## Reproduce the checks

From the repository root, run

```sh
python3 verification/related/verify_rectangular_boxes_at_3.py
```

The [checker](../verification/related/verify_rectangular_boxes_at_3.py)
separates powers of 3 from the remaining units in MacMahon’s formula.
It computes the units modulo $3^{60}$ and tests both valuations in 5,700 cases with $1\le a\le b\le c\le18$
and $1\le r\le5$. It also checks the 1,092 cases with $c\le12$ and
$r\le3$ by reconstructing the full counts from their prime factorizations.
