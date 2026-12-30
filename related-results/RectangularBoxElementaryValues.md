# An exact test for approximating a fixed coefficient by elementary values

**Partial answer · RECTBOX-U.** For an individual coefficient $w$ of
the box polynomial, let $C_p(w,n)$ be the smallest size of an elementary
expression with a value agreeing with $w$ to $n$ base-$p$ digits. We
specify the expressions below. Every $C_p(w,n)$ is computable, including
all choices of algebraic branches. With no bound on degree, height or
number of exponentials and logarithms,

```math
\boxed{w\text{ is non-elementary}\quad\Longleftrightarrow\quad
 C_p(w,n)\longrightarrow\infty.}
\tag{1}
```

**What is open.** We have no proof of the growth on the right for an
actual nonzero lower coefficient at a fixed integer box. The theorem
gives a sequence of exact finite tests. It does not turn the infinite
growth condition into a decision at one precision. The
[companion result](RectangularBoxPerturbation.md) proves why the
valuation law, initial digits and finite samples cannot by themselves
settle that growth. The [exact recurrence](RectangularBoxMacMahonRecurrence.md)
fixes the series uniquely and gives additional restrictions on its zeros.
The question for one nonzero lower coefficient remains open.

> **Audited proof draft · all primes.** This extends the
> [bounded algebraic test](RectangularBoxFixedValues.md#7-a-finite-test-for-any-individual-coefficient)
> to the full elementary class. The tests use elementary algebra and
> closed-disc preparation. Sections 1–6 use no transcendence hypothesis.
> Section 7 gives a separate conditional criterion. No new prime is
> assumed. See the [audit and sources](RectangularBoxExpressionAudit.md).
> No priority claim is made.

Run the [calculator](../verification/related/rectangular_box_expressions.py)
and [checker](../verification/related/verify_rectangular_box_expressions.py)
at the repository root with Python 3.10 or later. The first three
inputs are the prime, number of digits and maximum expression size.
Box inputs are the three positive sides and the coefficient index,
starting at zero. The residue mode is for separate test values.

```sh
python3 verification/related/rectangular_box_expressions.py 11 5 5 --box 1 2 4 0
python3 verification/related/rectangular_box_expressions.py 5 6 5 --residue 137
python3 verification/related/verify_rectangular_box_expressions.py
```

The first command returns the exact coefficient 1. The second rules
out all terms through five nodes for the six-digit prefix of 137
at 5. The integer 137 is elementary. A lower bound at one precision,
even a large one, is different from (1).

## 1. Precise expression class

Use $v_p(p)=1$, $v_p(0)=+\infty$, and let $\mathcal O$ be the
valuation ring in $\mathbb C_p$. As in [the fixed-box note](RectangularBoxFixedValues.md),
$E$ is the smallest algebraically closed subfield of $\mathbb C_p$
containing the algebraic numbers and closed under the convergent
exponential and the logarithm of units. This allows each individual
expression to use any algebraic constants. The size measure below
charges for constructing them. With arbitrary $p$-adic constants the
problem would be trivial.

A term is a finite ordered tree. Every node costs one, including
leaves. All outputs lie in $\mathcal O$. Use the following ten
labels. A root node has as many ordered children as its degree.

| Label | Arity | Allowed outputs |
| --- | ---: | --- |
| $0,1$ | 0 | The indicated constant |
| $+,-,\times$ | 2 | Sum, difference, product |
| inv | 1 | $1/y$ if $v_p(y)=0$ |
| div | 1 | $y/p$ if $v_p(y)\ge1$ |
| exp | 1 | $\mathcal E(y)=(\exp(p^2y)-1)/p^2$ |
| log | 1 | $\mathcal L(y)=\log(1+p^2y)/p^2$ |
| root | $k\ge2$ | Every root of $T^k+\sum_{i=0}^{k-1}y_iT^i$ |

Choose one output of each child independently, even for identical
subtrees. A failed condition discards just that choice. Terms with
no valid choices have no outputs. Repetition of an earlier choice is
permitted, so expanding a calculation with shared subexpressions into
a tree still includes the desired result. The size can increase.

**Lemma U1.** The union $S$ of all term outputs is exactly
$E\cap\mathcal O$.

All outputs are integral. For the root operation use monicity and
integral coefficients. For both normalized series the coefficient
of degree $i\ge1$ has valuation at least $i-1$, since
$v_p(i!)\le i-1$ and $v_p(i)\le i-1$. Every output is in $E$.
It is also in a finite extension of $\mathbb Q_p$, by induction,
since those extensions are complete.

Conversely put $F=S[1/p]$, the union of $p^{-a}S$ over $a\ge0$.
The arithmetic operations make $S$ a ring. The div operation gives
$F\cap\mathcal O=S$. If $0\ne y\in S$, write $v_p(y)=r/s$
with nonnegative integer $r$ and positive integer $s$. Then
$y^s/p^r$ is a unit in $S$. Its inverse times $y^{s-1}/p^r$ gives
$1/y$ in $F$. Thus $F$ is a field.

For a monic polynomial $P$ over $F$ of degree $k$, take $a$ so
large that $p^{ak}P(T/p^a)$ has integral coefficients. These lie in
$S$, so all roots of $P$ lie in $F$, with degree one immediate.
If $\exp(y)$ converges for $y\in F$, then $y\in S$ and
$\exp(y)^{p^2}=1+p^2\mathcal E(y)$. Algebraic closure gives the
desired branch in $F$. For a unit $u\in F$ choose a positive
integer $b$ with $u^b\in1+p^2\mathcal O$, using finiteness of the
unit quotient modulo $p^2$ in a finite extension containing $u$.
Then $\log_p u=p^2\mathcal L((u^b-1)/p^2)/b$ belongs to $F$.
This proves $F=E$ and the lemma. At 2 the normalization uses
$4\mathcal O$ throughout, inside the exponential convergence disc.
No logarithm branch or sign at 2 has to be recovered by inversion.

## 2. A polynomial for every term

For a term $\tau$, retain multiplicities and define

```math
P_\tau(T)=\prod_{y\text{ output of }\tau}(T-y).
```

An empty product is 1. We show that $P_\tau$ lies in $\mathbb Z_p[T]$
and can be computed to any requested coefficient precision, **including
its exact degree**. This step is important because an approximate
root might be singular or outside $\mathbb Q_p$.

Start with $T,T-1$. If any child is empty, so is the result.
For the remaining operations let $P_i$ be the child polynomials.
In the finite free algebra

```math
A=\mathbb Z_p[X_1,\ldots,X_k]/(P_1(X_1),\ldots,P_k(X_k))
```

let $M_i$ denote multiplication by $X_i$ in the monomial basis.
The rank is $\prod_i\deg P_i$. Over $\mathbb C_p$, triangularize the
individual companion matrices in their separate tensor factors.
The joint diagonal lists all independent choices of roots, with
multiplicity. This works also for multiple roots.

For addition, subtraction and multiplication take the characteristic
polynomial of the corresponding matrix expression. For the two
normalized analytic operations take the characteristic polynomial of
$\mathcal E(M_1)$ or $\mathcal L(M_1)$. The series converge in integral
matrices, and evaluating in triangular form gives the desired diagonal.
For a root node use

```math
\det\left(T^k I+\sum_{i=0}^{k-1}M_{i+1}T^i\right).
\tag{2}
```

Its diagonal factors are precisely the monic polynomials whose roots
we need. These operations require only the child polynomials modulo
$p^h$ for a result modulo $p^h$. For the analytic gates truncate
after degree $h$ by the coefficient bound in Section 1.

For inv and div with input $P$ of degree $d$ form, respectively,

```math
T^dP(1/T),\qquad P(pT).
```

Keep the monic factor of roots in the closed unit disc by
[closed-disc preparation](RectangularBoxLevelLaw.md#4-from-a-series-to-a-single-polynomial).
The first polynomial has constant term 1. A zero input contributes
a factor 1, and only inverses of units survive. In the second
polynomial the leading coefficient is $p^d$, so the minimum
coefficient valuation is at most $d$. This keeps exactly the roots
whose input valuation was at least one. In either case $h+d$ input
digits suffice. They determine the content, the largest index of
minimum valuation, and after normalization at least $h$ digits for
the monic lift. No individual root approximation is used.

## 3. Testing a prescribed ball

For a positive precision $n$ and $c\in\mathbb Z$ a term matches
if some output $y$ satisfies $v_p(y-c)\ge n$, allowing $y$ in
$\mathbb C_p$. The answer depends only on $c\bmod p^n$. Let
$d=\deg P_\tau$. If $d=0$ there is no match. Otherwise write

```math
P_\tau(c+p^nT)=\sum_{i=0}^d b_iT^i.
```

**Lemma U2.** The term matches exactly when
$v_p(b_0)\ge\min_{i\ge1}v_p(b_i)$. It suffices to know the
coefficients of $P_\tau$ to $nd+1$ digits.

Indeed a match is equivalent to a root on the closed unit disc after
the change of variable. Preparation gives positive degree precisely
when a positive index attains the minimum. Since $b_d=p^{nd}$,
the minimum is visible at the indicated precision. This handles both
repeated roots and arbitrarily close distinct roots. A test of
$P_\tau(c)\bmod p^n$ alone could give spurious matches.

For the implementation let $B_s$ be the maximum product of positive
integers summing to $s-1$, with empty product 1. Every term of size
at most $s$ has at most $B_s$ outputs counted with multiplicity. In
fact an internal node multiplies the output counts of its children
and contributes at most its arity as an extra factor. The arities
sum to the number of edges. Thus, when testing all sizes through $s$,
a table for exact size $i$ can store polynomials modulo

```math
p^{(n+s-i)B_s+1}.
```

A child has at least $B_s$ extra digits, sufficient for both filters.
Terms of the same size with identical stored polynomials can share
one representative since every parent only needs that residue and
the exact degree. The [matrix code](../verification/related/rectangular_box_expression_ops.py)
evaluates polynomial determinants using a single integer lift,
interpolating before reduction to avoid losing digits in factorial
divisions.

## 4. The unbounded criterion

**Theorem U3.** For any $z\in\mathbb Z_p$ accessible by its digits,
let $C_p(z,n)$ be the minimum number of nodes in a term matching
$z\bmod p^n$. This integer is computable from those $n$ digits,
is nondecreasing in $n$, and is $O_p(n)$. It is bounded in $n$
exactly for $z\in E$.

Enumerate the finite tables by increasing size until a match.
The least nonnegative integer representative works, and a base-$p$
Horner expression for it uses $O_p(n)$ nodes with the constants
built by addition. A match at $n+1$ gives a match at $n$. If $z$
is elementary, Lemma U1 provides a fixed term for it. Conversely,
there are only finitely many terms of bounded size and each has
only finitely many outputs. One of these outputs must match at
arbitrarily high precision, hence is exactly $z$. This proves (1).

**Application.** Take $z=w_j=[T^j]W$ for an individual positive
integer box at a fixed prime. Use the [determinant formula](RectangularBoxCoefficients.md#2-a-single-ratio-for-each-coefficient)
to supply the $n$ digits when $p\ge5$. At 2 and 3 the polynomial
is 1. In general $C_p(w_j,n)=1$ for the leading 1 and the forced
zeros below $m=\operatorname{ord}_0 W$. For a nonzero lower coefficient
the remaining goal is to show that for **each** size $s$ some
precision excludes all terms of that size or smaller. One cannot
replace this by exclusion through one fixed size. Allowing a
different index at each stage could establish non-elementarity of
some coefficient of a fixed polynomial by pigeonhole. It would not
identify the specified coefficient.

## 5. How large can the minimum get?

**Proposition U4.** In every open ball of $\mathbb Z_p$ there is
a computable $z$ with $C_p(z,n)>n/32$ for all sufficiently large
$n$. The same lower bound holds for Haar-almost every $z$. In
contrast the ordinary integers are dense and have bounded complexity
in $n$ for each fixed integer.

There are at most $4^j$ ordered tree shapes on $j$ vertices by
parenthesis encoding, and at most $10^j$ labellings. The branch
count is at most $2^{j-1}$ by bounding each arity $k$ by $2^k$.
Each output meets at most one integer residue class modulo $p^n$.
Thus terms through size $s$ cover fewer than $2^{7s+1}$ classes.
With $s=\lfloor n/16\rfloor$ the covered measure is at most
$2^{1-9n/16}$. Summability proves the almost-everywhere assertion
by the first Borel–Cantelli lemma.

For the effective assertion start with any prescribed prefix of
length $N\ge16$, extending the given prefix if necessary. Double
the length to $n=2N$. There are $p^N$ extensions and
$2^{7\lfloor n/16\rfloor+1}\lt p^N$. Choose the first extension
missing from the tables through size $\lfloor n/16\rfloor$.
Iterate. The tests terminate and monotonicity gives the asserted
bound between successive doublings. This is a construction of
individual non-elementary numbers. It does not use probability
to assign the conclusion to any particular box.

## 6. Why no general stopping rule follows

**Theorem U5.** For arbitrary uniformly computable families of
$p$-adic integers, elementary membership can be as hard as any
predicate of the form $\exists k\,\forall n\,R(e,k,n)$ with
computable $R$. More precisely, for each such predicate we can
construct uniformly computable $z_e$ in any prescribed residue ball
such that $z_e\in E$ exactly when the predicate holds. Conversely
membership in $E$ has this quantifier form for every such family
by Theorem U3. This is a statement about families with total
digit algorithms, without a promise that they come from boxes.

At stage $s\ge1$ compute the least $k\le s$ passing all tests
$R(e,k,n)$ for $0\le n\le s$, using $s+1$ when none passes.
The guess eventually stabilizes if and only if there is a witness.
Start with the prescribed digits. At a change of guess extend the
prefix to some length $N$ for which the number of extensions
exceeds $2^{7s+1}$. Pick the first extension avoiding all terms
of size at most $s$ by the finite tests. At any unchanged guess
append a single zero digit. Every stage adds digits, so this is
a uniform total construction. With finitely many changes the result
is an ordinary integer. Infinitely many changes force unbounded
minimum size. This proves the theorem.

In particular no algorithm decides this problem for all computable
inputs. The companion note transfers the limitation to a class of
prepared series. The exact MacMahon inputs form a much smaller
family. A theorem exploiting their specific arithmetic is still
possible.

## 7. A second test using a finite exponential identity

**Conditional proposition U7.** Assume the finite-tuple
[$p$-adic Schanuel statement](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/README.md)
that $k$ rationally independent arguments in the exponential disc
together with their exponentials generate a field of transcendence
degree at least $k$ over $\mathbb Q$. Let $w\in\mathbb Z_p$, in
particular any fixed coefficient.
If $a\ne0$ and $b$ are algebraic numbers, $z=aw+b$ is nonzero in
that disc and

```math
P(z,\exp z)=0
```

for an irreducible polynomial over $\overline{\mathbb Q}$ involving
both variables, then $w\notin E$. This is the $p$-adic analogue
of [Lin's criterion as presented by Chow, Theorem 1](https://timothychow.net/closedform.pdf#page=5).
We separate the input from the unconditional tests. We have no such
identity for a genuine nonzero lower coefficient.

**Proof.** If either coordinate of the pair were algebraic, the
other would be algebraic by irreducibility and dependence on both
variables. Indeed a specialization at an algebraic number cannot
annul every coefficient without giving a linear factor. This would
contradict the hypothesis for the single argument $z$. Thus each
coordinate is transcendental, and each is algebraic over the other.

Suppose $w\in E$. Start with $K_0=\overline{\mathbb Q}$ inside
$\mathbb C_p$. A term for $w$ gives a finite list $a_i$ in the
exponential disc. Let $K_i$ be the relative algebraic closure in
$\mathbb C_p$ of $K_{i-1}(a_i,\exp a_i)$. At each step either
$a_i$ or $\exp a_i$ is already in $K_{i-1}$. For the normalized
exp gate take $a_i=p^2y$. For the normalized log gate take
$a_i=\log(1+p^2y)$. The other gates are algebraic. Thus $z$
belongs to the final field.

Discard any argument in the rational span of previous ones.
Clearing denominators expresses a positive integer power of its
exponential as a product of integer powers of earlier exponentials,
so the discarded step adds nothing. Only integer combinations of
arguments in the disc are needed to use the exponential law.
By the hypothesis $\operatorname{trdeg}_{\mathbb Q}K_i=i$ for
the reduced list, since each step adds at most one.

Take the first $j$ with $z\in K_j$. Then $\exp z\in K_j$ too.
The hypothesis forces $z$ into the rational span of $a_1,\ldots,a_j$.
The coefficient of $a_j$ is nonzero by minimality, so
$a_j\notin K_{j-1}$ and $\exp a_j\in K_{j-1}$. Clearing denominators
again puts $\exp z$ in $K_{j-1}$, hence $z$ there too. This
contradiction proves the proposition.

For an explicit illustration let $u=\exp(p^2u)$ in $\mathbb Z_p$.
The map on the right contracts distances by $p^{-2}$, so the
unique solution is computable by iteration. Taking $z=p^2u$ gives
$P(X,Y)=X-p^2Y$. Thus under the same hypothesis $u\notin E$,
and $c+p^Nu$ is a non-elementary extension of any prescribed
integer prefix $c\bmod p^N$. This is an auxiliary example.
The unconditional construction in Section 5 uses no Schanuel input.
