# What can remain exceptional in the integer box count?

**Partial answer · RECTBOX-S.** For fixed expression size we can
describe all contributions of positive power growth to
[R4's integer count](RectangularBoxSparseExpressions.md). They must
come from polynomial parametrizations. In the one-nonzero-root case
the original complexity problem has a much smaller exceptional set,
of size $O_\varepsilon(N^\varepsilon)$ for every $\varepsilon>0$.
**We have no proof that the exceptional set is empty.**

> **Audited proof draft · structural follow-on.** See the
> [independent audit and prior work](RectangularBoxExceptionsAudit.md).
> The statements concern exact matches, unless a precision is explicitly
> specified. No priority claim is made.

## 1. Precise meaning of an exception

Fix a prime $p\ge5$, a positive integer first side $x$, and a closed
residue ball $B\subset\mathbb Z_p^2$ for $(y,z)$ consisting of
primitive triples with fixed content $\mu$ and degree $d$ in the
[level law](RectangularBoxLevelLaw.md). Write

```math
G_{x,y,z}(T)=p^\mu V(T) W(T),\qquad
W(T)=T^d+\sum_{j=0}^{d-1}w_j(y,z)T^j.
```

Here $V$ is an integral restricted unit. At positive integer points
the order $m$ of $W$ at zero depends only on $p$. Assume $d>m$.
At 2 and 3 the actual polynomial is 1. Zero sides are outside the
normalization. We exhibit no prime with $d>m$.

Use the [elementary field $E$ and expression grammar](RectangularBoxElementaryValues.md).
For a positive size bound $s$, let $X_s$ consist of the positive
integer pairs in $B$ for which some **nonzero** $w_j$ with
$m\le j\lt d$ is exactly an output of some term of size at most $s$.
We may restrict to any fixed subset of these indices. Put
$M_s(N)=\#(X_s\cap[1,N]^2)$.

By [U3](RectangularBoxElementaryValues.md#4-the-unbounded-criterion),
at one box the proposed divergence for every target means the pair
is outside $\bigcup_{s\ge1}X_s$. A size bound at every precision
for the same pair and same index forces an exact output by finiteness
of the branches through that size. At one precision alone the
[earlier bound R4](RectangularBoxSparseExpressions.md) still applies.

## 2. The exact count at every degree

**Theorem S1.** For each fixed $s$, there is a finite list of pairs
of rational polynomials $(P_i,Q_i)$, independent of $N$ and
$\varepsilon$. Write $h_i=\max(\deg P_i,\deg Q_i)\ge1$. Each map
is birational onto its image and, for all sufficiently large positive
integers $n$, gives a pair in $X_s$. After removing those families,
the count up to $N$ is $O_\varepsilon(N^\varepsilon)$ for every
$\varepsilon>0$. More precisely,

```math
M_s(N)=\sum_i c_i N^{1/h_i}+O_\varepsilon(N^\varepsilon),
\qquad c_i>0.
\tag{1}
```

The list may be empty. All constants may depend on $p,x,B,s$.
The same theorem holds for R4's larger grammar that also reads
the sides as unit-cost leaves. These are separate exceptional sets.
For either grammar one may also include zero matches in S1 by
omitting the nonvanishing test throughout the proof.
The conclusion is structural. The proof gives no algorithm to
produce the entire list.

In particular the count is either $\Theta(N)$, witnessed by a
positive integer arithmetic progression on a line, or $O(\sqrt N)$.
Any genuine term of positive power order requires a whole polynomial
family. Isolated matches remain possible in the error term.

### Proof, step 1. Finitely many algebraic curves suffice

For each term and index use the [analytic output polynomial argument
of R4](RectangularBoxSparseExpressions.md#1-analytic-equations-for-a-finite-list).
After passing to finitely many small balls, exact matches are described by

```math
J(y,z)=P_\tau(w_j(y,z))=0,\qquad w_j(y,z)\ne0.
```

The first condition is exact because the monic polynomial has precisely
the permitted outputs as roots. The functions are restricted analytic
in rescaled coordinates over $\mathbb Q_p$. By R3 and R4, $J$ is
nonzero as a germ at every center. An index or a term need not work
on all the balls.

We claim there is a **fixed finite union of algebraic curves over
$\mathbb Q_p$** containing every positive-dimensional semialgebraic
arc in these zero loci, up to subdivision. At a zero choose an integral
linear change and shrink as in R4 so that the lowest homogeneous
part is nonzero along the first coordinate direction. Write the new
coordinates as $u,v$. The coefficient of $u^q$ for that order $q$
is nonzero at $v=0$. Shrink the $v$ radius further if necessary.
After choosing the $u$ radius small and dividing by a scalar we
can make this coefficient a unit and all higher coefficients
strictly small, with all lower coefficients integral. Indeed the
lower coefficients vanish at $v=0$ and the higher ones gain powers
from the $u$ rescaling. The reduction can be taken to be $u^q$.
By [monic lifting](RectangularBoxIndividualFunctions.md#1-the-analytic-family-and-its-roots)
the zero locus in the chart is that of a monic polynomial in $u$
over $\mathbb Q_p\langle v\rangle$. Compactness gives finitely
many charts.

Factor each such polynomial over the fraction field of
$\mathbb Q_p\langle v\rangle$. For each irreducible factor dividing
a nonzero polynomial in $\mathbb Q_p[u,v]$, choose **one** such
polynomial. Its zero set contains the factor's zeros away from
finitely many parameter values. The excluded values come from
the denominators of the finitely many division identities, which
have finitely many zeros by one-variable uniqueness. Each exceptional
slice has only finitely many points by monicity. A remaining factor
meets any particular nonzero polynomial in only finitely many points.
Indeed the two are coprime over the fraction field, so clearing a
Bézout identity gives the same finite-slice argument for that polynomial.

This proves the claim. In more detail, a semialgebraic set of empty
interior in the plane is contained in the zero set of a nonzero
polynomial. By [Macintyre's description](https://library2.msri.org/books/Book39/files/denef.pdf#page=4)
the tests are Boolean combinations of polynomial equalities and
power predicates, locally constant away from the zeros of the
nonzero polynomials involved. Our analytic loci have empty interior.
After removing the chosen curves the residual set therefore contains
no positive-dimensional semialgebraic piece.

Apply [Cluckers, Comte and Loeser, Proposition 4.1.5](https://arxiv.org/pdf/1404.1952#page=40)
to that residual set in the **original** coordinates. It is subanalytic,
and no positive-dimensional block can remain. Such a block in a
curve lies in a semialgebraic set of dimension one and therefore in
a polynomial zero set, whereas the remainder meets each such zero
set only finitely often. The number of remaining integer points of
height at most $N$ is $O_\varepsilon(N^\varepsilon)$. This argument
chooses the curves before applying the counting theorem.

Only finitely many curves over $\mathbb Q$ need be considered.
Indeed expand each chosen polynomial in the original coordinates
in a rational basis of the finite-dimensional span of its coefficients
inside $\mathbb Q_p$. A rational point must annihilate every component
polynomial over $\mathbb Q$. It suffices to retain any nonzero one
and factor it over $\mathbb Q$. A rationally irreducible curve
which is not absolutely irreducible contributes only finitely many
rational points, since such points lie on distinct conjugate components.

### Step 2. Integer points on each retained curve

Discard the finitely many singular points. We may assume there
are infinitely many remaining integer points. On the
smooth projective normalization, [Siegel's theorem in the form
of Bilu, Fuchs, Luca and Pintér, Theorem S](https://real.mtak.hu/10012/1/dectcf50305.pdf#page=8)
gives genus zero and at most two geometric places at infinity,
counting the poles of either coordinate. The normalization has a
rational point and hence is [the projective line](https://stacks.math.columbia.edu/tag/0C6U).
There is at least one pole since a coordinate is nonconstant.

**Two poles.** Theorem S gives a real quadratic conjugate pair.
Represent the projective parametrization by homogeneous integral
forms $[P:Q:R]$ of the same degree $a$ without a common projective
zero. Thus $R$ is a constant times a power of a fixed irreducible
indefinite binary quadratic form. At a coprime integral parameter
$(u,v)$ the gcd of $P,Q,R$ is bounded. On each of the two standard
affine charts clear a polynomial Bézout identity and homogenize it.
The gcd divides fixed nonzero multiples of powers of $u$ and $v$,
which proves the bound by coprimality. For an integer image $R$
divides both other coordinates, so $|R|$ is bounded. Also
$\max(|u|,|v|)\ll N^{1/a}$ by compactness on the real unit square
boundary and the absence of a common zero.

The quadratic form thus has one of finitely many nonzero integer
values. After a fixed integral change such as completing the square,
each solution gives an algebraic integer of fixed nonzero norm in
the real quadratic field with both conjugates polynomially bounded
in $N$. This map is injective for a nonsquare discriminant.
Only finitely many principal ideals occur, since they divide
the norm. For each ideal the generators differ by units. The
[unit theorem](https://wstein.org/books/ant/ant/Ch8.html) gives one
infinite cyclic factor, so the two conjugate bounds give
$O(\log(2N))$ possible generators.

**One pole.** It is rational. Move it to infinity on the parameter
line. Both coordinates then are polynomials $P,Q$ in one parameter
over $\mathbb Q$. The denominator of a rational parameter giving an
integer pair divides a fixed integer $L$, by the rational root
theorem applied to a nonconstant coordinate minus its integral value
after clearing fixed denominators. Write the parameter as $n/L$.
Integrality is periodic in the integer $n$, by clearing denominators
in both polynomials.

### Step 3. Which of these points are matches?

In the one-pole case membership in the fixed residue balls from
Step 1 is a union of congruence classes of $n$ modulo a power of $p$,
by compactness and continuity. Refine these classes finitely until
the compositions with $J$ and $w_j$ are restricted analytic on
each parameter ball. This is possible by shrinking until the rescaled
coordinate polynomials have integral coefficients in each chart.
On each such ball $J$ either vanishes identically or has finitely
many zeros. In the former case $w_j\ne0$ excludes finitely many
parameters or the entire ball. Take the finite union over terms
and indices. Combining with integrality, we get a finite union of
ordinary arithmetic progressions up to finitely many exceptions.

On each of the two tails of a progression the positivity tests
eventually stabilize. Retain the positive tails and reparametrize
each by a positive integer. For a retained tail with maximal
polynomial degree $h$, the larger coordinate eventually equals a
polynomial of degree $h$ with positive leading coefficient $a_0$.
The number of parameters with both coordinates at most $N$ is
$a_0^{-1/h}N^{1/h}+O(1)$, by comparison with
$a_0(n\pm C)^h$ for fixed sufficiently large $C$. These maps are
birational, so a single curve counts all but finitely many image
points once after taking disjoint parameter classes. Distinct
irreducible curves intersect finitely often. Together with Step 1
this proves (1).

## 3. When there is one nonzero root

**Theorem S3b.** For every $\varepsilon>0$ and fixed $p$ and $x$,
uniformly for all nonzero $\alpha\in\mathbb Z_p$,

```math
\#\{1\le y,z\le N:G_{x,y,z}(\alpha)=0\}
  \ll_{p,x,\varepsilon} N^\varepsilon.
\tag{2}
```

Here and below the coordinates counted are positive integers.
The [line argument](RectangularBoxRootLines.md) alone eliminates
the power $N$ in (1) when $d=m+1$ for the original grammar.
The stronger [algebraic curve exclusion](RectangularBoxRootCurves.md)
eliminates all positive powers and permits the uniformity in (2).

Indeed the family defined by

```math
G_{x,y,z}(\alpha)=0,\qquad \alpha\ne0,\qquad yz(x+y+z)\ne0
```

on $\mathbb Z_p^3$ is subanalytic in $y,z,\alpha$. The
[series expansion](RectangularBoxIndividualFunctions.md#1-the-analytic-family-and-its-roots)
has polynomial coefficients $\gamma_j A_{2j+4}$ with integral
$A_{2j+4}$ and $\gamma_j\to0$. For fixed $\alpha$ choose
$t\in\mathbb C_p$ with $t^2=\alpha$. On this locus
$\Phi(tx,ty,tz)=0$. By S2 and S3 there is no analytic arc of
an algebraic curve over $\mathbb C_p$ in the locus. In particular
there can be no open subset and no positive-dimensional block.
Indeed the semialgebraic set containing a one-dimensional block
lies on a polynomial curve by the argument in Step 1. Away from
finitely many singularities and component intersections, a smooth
point gives an analytic curve chart. Infinitely many nearby block
points accumulating there force the identity on the chart and
then over $\mathbb C_p$ by one-variable uniqueness. The **family**
version of [Proposition 4.1.5](https://arxiv.org/pdf/1404.1952#page=40)
now gives (2), with the constant independent of $\alpha$.

### A prescribed root in an extension

On $B$ we can also count boxes having a prescribed nonzero root
$\alpha\in\mathbb C_p$, uniformly in $\alpha$. Such a root of $W$
must be integral and algebraic of degree at most $r=d-m$ over
$\mathbb Q_p$. Its minimal polynomial is monic over $\mathbb Z_p$
since all conjugates have the same norm. For each $1\le e\le r$
use the family of monic polynomials $D$ of degree $e$ over
$\mathbb Z_p$ with nonzero constant term. Impose

```math
 D\mid W/T^m .
```

This is a subanalytic family with the $e$ lower coefficients of $D$
as parameters, by monic division and local analyticity of $W$ on
the compact ball. For a fixed $D$, every point of its fiber shares
a fixed nonzero root in $\mathbb C_p$, whether or not $D$ is
irreducible. S3 excludes algebraic arcs, so the same uniform
counting theorem gives $O_{p,x,B,\varepsilon}(N^\varepsilon)$
for each fiber. Taking $D$ to be the minimal polynomial proves the
asserted uniformity. This avoids treating $\mathbb C_p$ itself as
a parameter sort in a theorem about $\mathbb Q_p$.

### How many exact outputs can occur?

**Lemma S3c.** For every integer $r\ge1$, the number of ordered
$r$-tuples of original grammar outputs of total size at most $s$ is at most
$(2/5)^r12^s$. Weight each ordered tree by the product of its
root-gate degrees, counting all possible branches even when some
fail or coincide. The generating series $A(z)$ by node count
satisfies

```math
 A=z\left(2+4A+3A^2+\sum_{k\ge2}kA^k\right).
```

The first three terms count leaves, unary gates and binary
arithmetic. Iterate the right side from zero to count trees of
bounded height. At $z=1/12$ the interval $[0,2/5]$ is preserved,
since the value at $2/5$ is $539/1350\lt 2/5$. Monotone convergence
gives $A(1/12)\le2/5$. In $A(z)^r$ each tuple through size $s$
contributes at least $12^{-s}$ at that argument, proving the lemma.

For $d=m+1$ the nonzero root is $-w_m$. The original grammar
outputs do not depend on the sides. Discard outputs outside
$\mathbb Z_p$ and zero, negate the rest and sum (2) to obtain

```math
\boxed{M_s(N)\ll_{p,x,\varepsilon}12^s N^\varepsilon.}
\tag{3}
```

In **every** degree on $B$, the number of pairs with **even one**
nonzero root expressible through size $s$ is
$O_{p,x,B,\varepsilon}(12^s N^\varepsilon)$ by the extension
argument. This includes every box with a nonzero root of bounded
expression size even if some other roots have no expression at all.

**A joint bound at any degree.** Return to $r=d-m$. Keep only tuples
in $\mathbb Z_p^r$ with first entry nonzero, as required at positive
integer boxes. Use $D=W/T^m$, so a prescribed tuple determines the
polynomial in the divisibility test. Summing
the bound for its fiber over all tuples from S3c gives

```math
\#\left\{(y,z)\in B\cap[1,N]^2:
  \lim_{n\to\infty}\sum_{j=m}^{d-1} C_p(w_j,n)\le s\right\}
 \ll_{p,x,B,\varepsilon} (2/5)^r 12^s N^\varepsilon .
\tag{4}
```

The limit can be infinite. For a given finite bound, monotonicity
and the finite-branch argument identify this condition with the
exact total size bound. For any $0<\eta\lt 2/\log_2 12$ take
$s=\lfloor(2/\log_2 12-\eta)\log_2 N\rfloor$ and
$0<\varepsilon<\eta\log_2 12$. The right side is $o(N^2)$.
Thus for a density-one fraction of the integer pairs on the ball,
the sum eventually exceeds this threshold in precision, with the
precision allowed to depend on the pair and $N$. This is a
height-dependent threshold. It gives no divergence in $n$ at a
**fixed** height.

### A precision bound for almost every $p$-adic pair

**Corollary S3d.** For Haar-almost every $(y,z)$ in $B$, simultaneously
for $m\le j\lt d$,

```math
 \liminf_{n\to\infty}\frac{C_p(w_j,n)}{n}\ \ge\ \log_{12}p.
```

Indeed for a scalar chosen in $\mathbb Z_p$ with Haar probability,
each output at precision $n$ covers at most one residue class,
even for outputs in extensions. By S3c the measure covered through
size $\lfloor(\log_{12}p-\delta)n\rfloor$ is at most $12^{-\delta n}$
for $0<\delta<\log_{12}p$. Summing over $n$ and taking a countable
sequence $\delta\downarrow0$ gives the scalar result. Apply the
[local inverse argument of R3](RectangularBoxIndividualFunctions.md)
to each coefficient, whose gradient is nonzero off a null set.
The ordinary integer pairs themselves form a null set.

## 4. What is missing for a single coefficient?

A constant elementary symmetric sum need not keep even one root
fixed when $r>1$. For example two varying numbers $u$ and $1-u$
have constant sum. The [reduction at infinity](RectangularBoxReductionAtInfinity.md)
gives a separate sufficient condition for eliminating every polynomial
family for one nonzero coefficient, without fixing any root. The
[rank criterion](RectangularBoxCoefficientRank.md) treats a possible
cancellation among roots at one box under an explicit extra hypothesis.

Even if (3) held for every individual coefficient and every degree,
it would allow a single matching pair to survive forever. For example
the nested abstract exceptional sets consisting of one fixed pair
for all sizes and precisions satisfy all these upper bounds.
This is a limitation of the estimates. It gives no counterexample
for the actual $W$. Excluding all such matches, with no size limit,
remains open.
