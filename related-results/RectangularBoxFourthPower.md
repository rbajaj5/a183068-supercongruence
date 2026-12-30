# Fourth-power divisibility for every rectangular box

**Every rectangular box works.** If we divide the new count by the $p$th
power of the preceding count, the same precision holds except at $p=2$
when all three sides are odd. Then the quotient loses exactly two powers
of 2. The preceding count supplies both.

> **Audited proof draft · dyadic complete.** The count congruence is
> [Peter Bala's Conjecture 1 on A352656](https://oeis.org/A352656).
> [Andrew R. Epstein](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L31-L44)
> and [Open Math Agents](https://github.com/lefttosolve2/open-math-agents/blob/496c99a567a9250656f75d8fd784037d4bd0462c/proofs/oeis-a352656.lean#L1714-L1731)
> already prove it. This elementary argument gives a formula for the
> quotient modulo $p^{4r}$ and an exact valuation in the exceptional case.
> The [audit and prior work](RectangularBoxAudit.md) explain the overlap.
> No priority or external review is claimed.

Run `python3 verification/related/verify_rectangular_fourth_power.py` from
the repository root with Python 3.10 or later.

## The theorem

Let $P(a,b,c)$ be the number of plane partitions in a box of positive integer dimensions $a,b,c$. Fix a prime $p$ and set $P_r=P(p^ra,p^rb,p^rc)$ for $r\ge0$.

For every such starting box and every $r\ge1$,

```math
P_r\equiv P_{r-1}^{\,p}\pmod {p^{4r}}\qquad(r\ge1).
```

For the rational quotient $U_r=P_r/P_{r-1}^{\,p}$, the classification is different. Its denominator after cancellation is prime to $p$, and

```math
\begin{aligned}
U_r&\equiv1\pmod{p^{4r}} &&\text{if }p\text{ is odd or }abc\text{ is even},\\
v_2(U_r-1)&=4r-2 &&\text{if }p=2\text{ and }abc\text{ is odd}.
\end{aligned}
```

In that exceptional case the count difference satisfies

```math
v_2(P_r-P_{r-1}^2)=2^r v_2(P_0)+4r-2.
```

We normalize $v_p(p)=1$ and use rational congruences only with denominators
prime to $p$ after cancellation. We keep the same prime throughout the
iteration. If any side is zero, every count and quotient is 1. We assume
positive sides from here on.

For example, doubling the unit cube gives $20-2^2=16$, but
$20/2^2-1=4$. This also proves that the uniform exponent $4r$ cannot
be increased by one for every prime, box and step.

## 1. Pairing diagonals in translated squares

Put $q=p^r$, $D=abc(a+b+c)$ and define

```math
W(q)=\sum_{\substack{q\lt s\lt 2q\\p\nmid s}}\frac1s.
```

We first prove the finite congruence

```math
\boxed{\ U_r\equiv 1+q^2D\,W(q)\pmod {q^4}.\ }
\tag{1}
```

By [MacMahon's boxed plane-partition formula](https://www.symmetricfunctions.com/planePartitions.htm), telescoping in the height gives

```math
P(qa,qb,qc)=\prod_{i=1}^{qa}\prod_{j=1}^{qb}
\left(1+\frac{qc}{i+j-1}\right).
```

For $1\le s\lt A+B$, the number of pairs with $i+j-1=s$ in an $A\times B$ rectangle is

```math
m_{A,B}(s)=\min(s,A,B,A+B-s).
```

Indeed $i$ runs from $\max(1,s+1-B)$ to $\min(A,s)$. Thus $m_{qa,qb}(pt)=p\,m_{qa/p,qb/p}(t)$. The factors for which $p\mid i+j-1$ multiply to exactly $P_{r-1}^{\,p}$. The remaining product equals $U_r$ and consists of $p$-units. In particular,

```math
v_p(P_r)=p\,v_p(P_{r-1})=p^r v_p(P_0).
\tag{2}
```

Tile the $qa\times qb$ rectangle by $q\times q$ squares. Write $i=uq+x$ and $j=vq+y$, with $0\le u\lt a$, $0\le v\lt b$ and $1\le x,y\le q$. Write $d=u+v$.

In each square we removed every diagonal with $p\mid x+y-1$, including the central diagonal $x+y-1=q$. For each $1\le t\lt q$ with $p\nmid t$, the two diagonals $t$ and $2q-t$ each have $t$ cells. Their denominators in the full rectangle are

```math
s_1=dq+t,\qquad s_2=(d+2)q-t.
```

Pairing one factor from each diagonal gives

```math
\left(1+\frac{qc}{s_1}\right)\left(1+\frac{qc}{s_2}\right)
=1+\frac{q^2 c(2d+2+c)}{s_1s_2}.
```

Every correction is a multiple of $q^2$. Modulo $q^4$ we therefore add the corrections, with multiplicity $t$, and discard products of two or more corrections. The key identity is

```math
s_1s_2=t(2q-t)+d(d+2)q^2,
\qquad
\frac{t}{s_1s_2}\equiv\frac1{2q-t}\pmod {q^2}.
```

The offset $d$ has disappeared from the denominator modulo $q^2$.
As $t$ runs over the allowed indices, $2q-t$ runs through the summation
set for $W(q)$ once. Thus the product in this square is congruent to
$1+q^2c(2d+2+c)W(q)$ modulo $q^4$. The weights sum to

```math
\sum_{u=0}^{a-1}\sum_{v=0}^{b-1} c(2u+2v+2+c)=abc(a+b+c).
```

Products of corrections from different squares also vanish modulo $q^4$. This proves (1).

## 2. The reciprocal sum, including 2 and 3

The involution $s\mapsto3q-s$ permutes the indices of $W(q)$. Summing over all indices, even if there is a fixed point, gives the exact identity

```math
2W(q)=3qK,\qquad
K=\sum_{\substack{q\lt s\lt 2q\\p\nmid s}}\frac1{s(3q-s)}.
```

These $s$ represent the units modulo $q$ once each. Since $s(3q-s)\equiv-s^2\bmod q$ and inversion permutes those units,

```math
K\equiv-\sum_{\substack{1\le u\lt q\\p\nmid u}}u^2\pmod q.
```

Subtract the squares of the multiples of $p$ from the sum of all squares to obtain

```math
\sum_{\substack{1\le u\lt q\\p\nmid u}}u^2
=\frac{q(p-1)(2q^2/p-1)}6.
```

Here the right side is an integer identity obtained before taking residues. For $p\ge5$, this is divisible by $q$, giving $v_p(W(q))\ge2r$. For $p=3$ and $p=2$ the displayed integer has valuation exactly $r-1$. The congruence for $K$ is modulo $p^r$, so $v_p(K)=r-1$ at these two primes. The identity $2W=3qK$ now yields

```math
v_3(W(3^r))=2r,\qquad v_2(W(2^r))=2r-2.
```

In particular, (1) proves the quotient result at every odd prime. At 2
we took valuations in the exact identity, retaining $v_2(2)=1$ on the
left. The first lift $q=2$ has one fixed index $s=3$, with
$W(2)=1/3$ and $K=1/9$.

## 3. The missing two factors at 2

If at least two side lengths are even, then $4\mid abc$. If exactly one is even, then $abc$ and $a+b+c$ are both even. In either case $4\mid D$, so (1) again gives $U_r\equiv1\bmod 2^{4r}$.

If all sides are odd, $D$ is odd. In (1) the correction $q^2D W(q)$ has valuation exactly $4r-2$, strictly below the modulus exponent $4r$. Hence $v_2(U_r-1)=4r-2$.

In particular $U_r\equiv+1\pmod4$. At the first lift (1) reads
$U_1\equiv1+4D/3\pmod{16}$, so the odd case has $U_1\equiv5\pmod8$.

It remains to pass to the count difference. Complementing and rotating a plane partition by $180^\circ$ sends its height array to

```math
h'_{ij}=c-h_{a+1-i,b+1-j}.
```

For three odd side lengths this involution has no fixed point. Its central entry would have to equal $c/2$. Thus $P_0$ is even, and (2) shows that $P_{r-1}$ stays even. In fact in the all-odd case

```math
v_2(P_r-P_{r-1}^2)
=v_2(P_{r-1}^2)+v_2(U_r-1)
=2^r v_2(P_0)+4r-2\ge4r.
```

In all other cases multiply the quotient congruence by the integer
$P_{r-1}^{\,p}$. This proves the theorem.

## Scope and checks

- For $1\times3\times4$ at $p=3$, $P_0=35$ and
  $P_1=217{,}233{,}856{,}319{,}480$. The [separate result at 3](RectangularBoxesAt3.md)
  gives the stronger exact exponent $4r+1$ at every step for this example.
- Composite dilation can fail already at the first step. For the unit
  cube, $P(6,6,6)-2^6=1{,}478{,}619{,}421{,}072$ has remainder 160 modulo $6^4$.

The [checker](../verification/related/verify_rectangular_fourth_power.py)
checks (1), (2) and both classifications on 14,196 steps. It also
computes 448 pairs of full integer counts, reconstructs 216 small counts
from rows, and tests individual cells in 240 translated squares.
The [audit](RectangularBoxAudit.md) lists the ranges and the independent
checks of the argument.
