# What the full rational MacMahon shift determines

**Partial answer · RECTBOX-R.** The complete rational right-hand side
recovers the prime and the unordered primitive integer box. It even
gives algebraic independence of all integer translates of the
logarithmic dilation function as functions. We still do not know how
to force $C_p(w,n)\to\infty$ for a specified nonzero lower coefficient
$w$ at a **fixed integer box**.

> **Audited proof draft · structural follow-on.** R1–R2 below use the exact
> rational functions. [R3](RectangularBoxIndividualFunctions.md)
> treats every lower coefficient as a function of the sides, including
> when there are several nonzero roots. [R4](RectangularBoxSparseExpressions.md)
> counts possible integer exceptions to any fixed expression size.
> [R5](RectangularBoxRationalDerivatives.md) proves every nonzero
> rational zero of $F$ in the disc is simple, at a fixed integer box.
> See the [independent audit and literature search](RectangularBoxFullShiftAudit.md).
> No priority claim is made.

The [previous calculation](RectangularBoxMacMahonRecurrence.md)
gives an exact digit test from the shift. The unresolved step is
the existence, **for each** size bound, of a precision at which all
terms through that size fail at the given box. The modified example
M6 preserved the pole sums and changed the right-hand side. R1
explains precisely why this is impossible inside the MacMahon family.

## 1. Data and notation

Fix a prime $p\ge5$ and positive integer sides $\xi=(x,y,z)$.
Remove their largest common power of $p$ first. Call this primitive
at $p$. Put $S=x+y+z$, $D=xyzS$ and define the finite vector $b$
by

```math
\sum_k b_k X^k=1-(1-X^x)(1-X^y)(1-X^z).
```

Thus $b_k$ counts singles and the total positively, pairs negatively.
For the [seven-term function](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms)
and the [level polynomial](RectangularBoxLevelLaw.md), put

```math
F(t)=\sum_k b_k f(kt)=Dt^4G(t^2),\qquad
G=p^\mu V W,\qquad A(t)=F'(t)/t .
```

These are restricted series on the closed unit disc of $\mathbb C_p$,
with $A(0)=F(0)=0$, $V$ an integral unit and $W$ monic. By
[M1](RectangularBoxMacMahonRecurrence.md#2-a-rational-first-difference),

```math
\Delta A(t)=R_b(t)=\sum_k b_k(pk)^2
 \sum_{\substack{1\le a\lt pk\\p\nmid a}}\frac1{pkt+a},
\qquad\Delta h(t)=h(t+1)-h(t).
\tag{1}
```

The rational function in (1) is proper, with simple poles in the
ordinary real interval $(-1,0)$. Each denominator is a unit on the
$p$-adic disc. We use distinct boxes at the same prime in Section 3.

## 2. Exact inverse, even when the prime is omitted

**Theorem R1.** The sums of residues of $R_b$ on each orbit modulo
$\mathbb Z$, with the orbits labelled, determine the entire rational
function. From it one can recover $p$ and the unordered primitive
triple. A nonzero rational first difference added to $R_b$ can never
give another MacMahon right-hand side.

Indeed every orbit has at most one representative in $(-1,0)$.
Properness leaves no polynomial part. A rational first difference
has every orbit sum zero by telescoping, even if it has higher poles.
This proves the first and last assertions. It matters that both
functions being compared have the stated form.

### Which prime?

Let $r_d$ be the residue at $-1/d$ for $d\ge2$, zero if absent.
Every pole denominator in lowest terms is divisible by $p$.
Every reduced fraction $-u/d$ with $0\lt u\lt d$ has the same residue
$r_d$ as $-1/d$, since $pk=hd$ contributes the factor $a=hu$
exactly when $p\nmid h$ for $p\mid d$. In particular

```math
r_{pk}=\sum_{\substack{h\ge1\\p\nmid h}} pkh\, b_{kh}.
\tag{2}
```

The greatest common divisor of the actual pole denominators is
**exactly $p$**. First, the least side not divisible by $p$ has
positive signed multiplicity. A pair summing to it would need a
strictly smaller such side. Take the largest $p$-unit index $k$
with $b_k\ne0$. Then (2) gives $r_{pk}=pkb_k\ne0$, so the gcd
contains only one factor of $p$.

Suppose another prime $\ell$ divided all the denominators. For every
$k$ coprime to $\ell$ we would have

```math
0=\sum_{\gcd(h,p\ell)=1}\mu_{\rm Mob}(h)\, r_{pkh}
 =p\sum_{e\ge0}k\ell^e b_{k\ell^e},
\tag{3}
```

where $\mu_{\rm Mob}$ is the Möbius function. Expand (2) and sum
over the divisors of the part coprime to $p\ell$. Only pure powers
of $\ell$ remain. All sums have finite support.

Take $k=S/\ell^{v_\ell(S)}$. The total contributes $S$ inside the
last sum. Any contributing pair is strictly smaller than $S$ and
has the form $S/\ell^j$ with $j\ge1$, hence is at most $S/2$.
The three pairs sum to $2S$, so they cannot all contribute. Even
two cannot contribute as much as $S$, since the remaining pair is
strictly smaller than $S$. Singles only increase the sum. This
contradicts (3) and proves the gcd assertion.

### Recovering the sides

With $p$ known, recover the whole finite vector by

```math
b_k=\frac1{pk}\sum_{\substack{h\ge1\\p\nmid h}}
        \mu_{\rm Mob}(h)\,r_{pkh}.
\tag{4}
```

This is (2) inverted over multiples prime to $p$.
The largest denominator is $pS$ because the total contributes alone
there. In $1-\sum b_kX^k$ the first nonconstant term gives the
minimum side as exponent and its multiplicity as the negative
coefficient. Divide by the corresponding factors and repeat.
To recognize an arbitrary proposed table, also verify all reduced
fractions and residues against the reconstructed triple. Properness,
simplicity and the pole interval are part of the test.

The primitive qualification is needed. For example the right side
from $(p,\xi)$ is identical to that from $(p,p^a\xi)$ **after**
stripping the common $p$-power in both inputs. The reconstruction
concerns the normalized box.

## 3. Algebraic independence of all translates

**Theorem R2.** At a common prime take finitely many boxes whose
vectors $b$ are linearly independent over $\mathbb Q$. Denote
their functions by $F_i,A_i$. The following whole family is
algebraically independent over $\mathbb C_p(t)$, in the sense
of every finite subfamily.

```math
\{F_i(t+j): j\in\mathbb Z\}\quad\text{and}\quad
\{A_i^{(n)}(t):n\ge0\}\qquad\text{for all }i.
\tag{5}
```

For a dependent list the only polynomial relations follow from
the linear relations on the vectors applied at each common shift
or derivative order. Indeed both functions are linear in $b$,
so one can eliminate the dependent boxes using a basis. In
particular (5) holds for **one fixed positive integer box**.

### The derivatives

Write $C=\mathbb C_p$. The derivatives of all $A_i$ are
algebraically independent over $C(t)$. Otherwise a nontrivial
constant linear combination of the corresponding $R_{b_i}^{(n)}$
would be a rational first difference. To recall the
[additive difference proof](RectangularBoxMacMahonRecurrence.md#3-what-the-poles-prove),
choose a relation with least graded lexicographic leading monomial
for a fixed finite list and normalize its leading coefficient.
Translate by one, replacing each variable by itself plus its
rational increment. Subtraction and minimality give equality.
The top homogeneous part then has periodic rational coefficients,
hence constants. Comparing one degree lower yields the claimed
rational difference, since the gradient of the top part is nonzero.

At the highest derivative order used, the combined vector of
weights is nonzero by linear independence, which is unchanged on
passing from $\mathbb Q$ to $C$. For its largest supported $k$,
the pole $-1/(pk)$ survives by (2) and has no other pole in its
integer orbit. Thus the top pole order has nonzero sum in that
orbit, impossible for a rational first difference.

### The logarithms

Use the [centered identity M4](RectangularBoxRootTranslates.md#1-the-rational-second-difference)

```math
L_i(t)=F_i(t+1)-2F_i(t)+F_i(t-1)=\log_p Q_i(t),\qquad
Q_i(t)=\prod_k\prod_{\substack{|a|\lt pk\\p\nmid a}}
 (pkt+a)^{b_{i,k}(pk-|a|)} .
\tag{6}
```

In particular $Q_i(t)\in1+p^2\mathcal O_{\mathbb C_p}$ on the disc.
All $L_i(t+j)$ are algebraically independent over $C(t)$. Their
derivatives are logarithmic derivatives of rational functions.
No nonzero constant linear combination of these derivatives is a
rational derivative. Take the smallest shift $j$ used and the
largest supported $k$ in its combined vector. The residue at
$1-1/(pk)-j$ is the nonzero combined weight. All smaller blocks
and all larger shifts have their poles strictly to its left.
A rational derivative has zero residues.

To see why this suffices, differentiate a minimal normalized
polynomial relation as in the preceding argument, with variables
replaced on differentiation by the rational derivatives just
described. The leading monomial disappears, so the resulting
polynomial must be zero. Its top degree forces the original top
homogeneous part to be constant in $t$. The next degree gives
the impossible combination.

### Recovering the first two values

Put $P_i=\Delta F_i$, $H_i=tP_i-F_i$. Direct differentiation gives

```math
P_i'= A_i+(t+1)R_{b_i},\quad H_i'=P_i+t(t+1)R_{b_i},
\qquad H_i''= A_i+(t+1)R_{b_i}+(t(t+1)R_{b_i})'.
\tag{7}
```

Over $K=C(t)$ with **any finite list** of the logarithms (6) and
their translates adjoined, all derivatives of all $H_i$, including
order zero, are algebraically independent. Indeed $K$ is stable
under differentiation and has finite transcendence degree over
$C(t)$. If the number of boxes is $r$, the derivatives of orders
$0,\ldots,N$ have transcendence degree at least $r(N-1)-O(1)$
over $K$ by (7) and independence of the $A_i$ derivatives.

If a relation existed, choose a minimal dependent finite subset
over $K$ and a member $H_i^{(q)}$ of maximal order in it. There
is a polynomial relation involving this member with nonvanishing
partial derivative there, by minimality and separability. Repeated
differentiation solves for each $H_i^{(q+s)}$, $s\ge1$, using its
lower orders, the other functions through order $q+s$ and $K$.
The coefficient of the highest derivative is the same nonzero
partial derivative at each step. This gives at most
$(r-1)(N+1)+q+1$ independent quantities for large $N$, a contradiction.

By (7) this also gives joint independence of $F_i,P_i$ and the
$A_i$ derivatives over $K$, since the change of variables is
invertible over $C(t)$. On any interval of integer shifts containing
0 and 1, the list of $F_i(t+j)$ is related by an invertible linear
transformation to $F_i(t),P_i(t)$ and the centered differences at
all interior indices. Take these logarithms in $K$ and use their
independence. Enlarging a finite interval as needed proves (5).

## 4. What happens on evaluation?

For a target $w=w_j$ with $0\le j\lt d$, $w\ne0$, use the
[elementary field and size function](RectangularBoxElementaryValues.md).
For **one fixed** box the following are equivalent.

1. $C_p(w,n)\to\infty$.
2. The numbers $R_b^{(q)}(w+j)$ for $q\ge0$, $j\in\mathbb Z$
   are linearly independent over $E$ modulo $E$.
3. The numbers $L(w+j)$ for $j\in\mathbb Z$ are linearly
   independent over $\mathbb Q$ modulo $E$.

In fact if $w\in E$, all these values lie in $E$ by (1) and (6).
Otherwise $w$ is transcendental over $E$ by algebraic closure.
Any nontrivial finite combination in item 2
is the evaluation of a nonconstant rational function over $E$.
Use the disjoint pole intervals and the top derivative at one pole.
In item 3 clear denominators and exponentiate the alleged
combination in $E$. The logarithms lie in $p^2\mathcal O_{\mathbb C_p}$.
This would put a nonconstant rational product of translates of $Q$
in $E$ at $w$, impossible by the extreme residue argument in
Section 3. Now use [U3](RectangularBoxElementaryValues.md#4-the-unbounded-criterion).

These equivalences leave item 1 open.
For instance at every positive integer argument the original
$F(t+j)$ are elementary by evenness, $F(0)=0$ and the MacMahon
counts. Thus the independence of (5) can collapse on a dense set
of inputs in $\mathbb Z_p$.

**Boundaries.** At 2 and 3 the earlier [level law](RectangularBoxLevelLaw.md)
gives $W=1$ and $\mu=2,4$ respectively. Zero sides give constant
count one and are excluded. Neither forced zero coefficients nor
the leading 1 have unbounded size. None of these arguments requires
or supplies a prime with nonconstant $W$.

**What can be excluded at this very box?** By [R5](RectangularBoxRationalDerivatives.md)
no repeated factor $(T-t^2)^2$ with nonzero rational $t$ is possible.
For $p$-integral $t$ this is the derivative theorem. Otherwise
integrality excludes even the first factor. In the case
$W=T^m(T+w_m)$ a rational candidate $w_m=-t^2$ would give just
a simple root. Even the transcendence of the derivative there is
compatible with an elementary value because the derivative is a
finite sum of algebraic multiples of logarithms and a rational term.

## 5. Reproduction

Run the [inverse](../verification/related/rectangular_box_full_shift.py)
and [checks](../verification/related/verify_rectangular_box_full_shift.py)
with Python 3.10 or later. The inverse example constructs the full
table and discards its inputs before reconstruction.

```sh
python3 verification/related/rectangular_box_full_shift.py 7 2 3 5
python3 verification/related/verify_rectangular_box_full_shift.py
```
