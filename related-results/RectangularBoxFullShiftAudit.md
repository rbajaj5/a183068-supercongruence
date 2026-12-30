# Audit of the full rational shift

**Verdict · December 30, 2026.** The five unconditional results below
are audited drafts. Independent AI-assisted reviewers read the proof
texts separately from their authors. R3 received two independent
reviews. This is internal checking. Conventional specialist review
remains open. These are structural follow-ons to RECTBOX-E, U and M.
No priority claim is made.

| Result | What it establishes | What it leaves open |
| --- | --- | --- |
| [R1](RectangularBoxFullShift.md#2-exact-inverse-even-when-the-prime-is-omitted) | The labelled residue sums recover the entire right-hand side, prime and normalized box | The sums alone do not force a general rational function to have this form |
| [R2](RectangularBoxFullShift.md#3-algebraic-independence-of-all-translates) | All integer translates of the dilation logarithm, jointly with the normalized derivative and its derivatives, are algebraically independent as functions for one box | Independence after evaluation at a specified argument |
| [R3](RectangularBoxIndividualFunctions.md) | All lower coefficient functions starting at $m$ are algebraically independent on a fixed-degree ball with $d>m$. Almost every pair has eventual size greater than $n/32$ for each | Arithmetic at a specified integer pair |
| [R4](RectangularBoxSparseExpressions.md) | For fixed first side and size budget, only $O(N)$ pairs up to $N$ on such a ball can have even one exact match | A given integer pair can remain exceptional at all precisions |
| [R5](RectangularBoxRationalDerivatives.md) | At a fixed integer box, no nonzero rational input in the disc is critical. Any zero there is simple | Simple zeros, nonsquare rational roots of $W$ and general elementary coefficients |

**The requested growth remains open.** For a genuine nonzero lower
coefficient $w$ at a specified positive integer box, we need
$w\notin E$. The [equivalent tests](RectangularBoxFullShift.md#4-what-happens-on-evaluation)
keep that same difficulty. The quantifiers in R4 allow the exceptional
sets to grow with the size bound. Even a countable union of finite
sets could cover all positive integer boxes.

## Prior work

The search covered arXiv (including full-text and abstract searches),
journal sources, university notes, OEIS, general web results and the
[previous audit](RectangularBoxRecurrenceAudit.md#prior-work).
Queries combined A183068, plane partitions, MacMahon recurrences,
higher-order Wolstenholme primes, discrete residues, algebraic
independence of translates, differential transcendence, Kähler
differentials, analytic sublevel sets, $p$-adic integer-point counting,
multiple log-gamma, harmonic sums and rational digamma values.
I found no proof of the specified growth or an exact match for the
combined box statements. Searches can miss equivalent results in
other terminology.

* The discrete residues of Chen and Singer are the classical
  obstruction to rational summation. See
  [Arreche and Sitaula](https://arxiv.org/abs/2402.07328).
  R1 uses only the easy telescoping direction. It then uses the
  special support and signed multiplicities in this problem.
* The algebraic-dependence step for additive shifts is an instance
  of [Dreyfus and Hardouin, Lemma C.11](https://arxiv.org/pdf/1902.10558#page=39).
  Compare [Adamczewski, Dreyfus and Hardouin](https://arxiv.org/abs/1910.01874)
  on differential transcendence for linear difference equations and
  [Adamus](https://arxiv.org/abs/2109.11448) for Morita's gamma function.
  R2 handles a family of boxes, its two primitives and all logarithmic
  translates using the precise residues in this recurrence.
* The action of derivations on algebraic differentials has a long
  history in functional transcendence, for instance in Ax's method
  as described in [Scanlon's notes, p. 20](https://swc-math.github.io/aws/2023/2023ScanlonNotes.pdf#page=20).
  R3 proves its elimination argument directly. It requires no
  Schanuel conjecture or independence assumption on zeta values.
* R4 uses one-variable [Weierstrass preparation, Corollary 15.10](https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf#page=59).
  Compare the literature on small values and measures over local fields,
  including [Beresnevich, Datta and Ghosh](https://arxiv.org/abs/2209.10456).
  We count points along ordinary integer lines after a local change of
  coordinates. We do not assume an integer-point bound for the
  transcendental part of a definable set.
* [Murty and Saradha](https://www.impan.pl/shop/publication/transaction/download/product/82486)
  and [Chatterjee and Gun](https://www.impan.pl/shop/publication/transaction/download/product/82806)
  study transcendental values in the $p$-adic digamma setting.
  R5 derives a finite Fourier formula for the continuous sum of
  reciprocals of units, so no identification of different digamma
  normalizations is needed. The arithmetic input is
  [Kaufman's theorem as stated in Chatterjee and Gun, Theorem 2.3](https://www.impan.pl/shop/publication/transaction/download/product/82806#page=5).
  The ordinary character argument uses [Dirichlet nonvanishing, Kedlaya,
  Theorems 3.10 and 3.11](https://kskedlaya.org/ant/chap-lfunc.html).
  The seven weights and possible cancellations require a separate
  argument even when one knows transcendence of individual values.

## Mathematical review

**R1.** Properness and the open interval of length one eliminate
polynomial and translation ambiguity. In the gcd step it would be
incorrect to assume a pole at $-1/p$. The cube already cancels it.
A maximal supported $p$-unit index supplies a denominator with
$p$-order one. At a different prime the partial Möbius inversion
leaves exactly the terms on one geometric progression. In the
progression containing $S$, all contributing pairs together have
sum strictly less than $S$, even at 2. The inverse checks all
numerators after reconstructing the sides. The early size rejection
uses $\varphi(d)^2\ge d/2$, obtained by multiplying
$\varphi(\ell^a)^2/\ell^a=\ell^{a-2}(\ell-1)^2$ over prime powers.
Only the factor for $2^1$ is smaller than one.

**R2.** The highest derivative in the additive relation and the
extreme pole in a logarithmic derivative survive after combining
equal indices. Linear independence of the vectors prevents a whole
block from disappearing. Only finitely many logarithms enter a
putative relation. Their field is stable under differentiation,
so the loss in transcendence degree is bounded independently of
the derivative order. A separable relation would lose at least
one new derivative per order. The second primitive in (7) is
essential for treating both initial translates. The specialization
test uses rational independence for logarithms so powers can be
cleared before exponentiation. It cannot be applied assuming the
coefficient is already transcendental over $E$.

**R3.** Preparation on a small parameter ball preserves the monic
degree. Passing first to the squarefree part over the meromorphic
field avoids assuming simplicity. The seven directions on each
root surface are distinct by the earlier line lemma. The algebraic
differential need not obey the analytic chain rule. Its failure is
measured by the vectors in Section 3. The chain rule is used for
coordinate derivatives, whose action descends to the quotient
because the subfield is stable. In (5) the differential is applied
before contracting with a tangent vector with variable coefficients.
Each elimination removes a term in a competing direction without
killing the highest term in the isolated sequence. Three tangent
vectors give equality of the multipliers. The negative homothety
would make a nonconstant product of linear forms constant. A constant
ratio of two roots is excluded using both arbitrary and integer
shift cases in Section 2. This proves independence of every coefficient
in the stated range. The almost-everywhere size estimate uses local
invertibility away from null sets. Countably many ordinary integer
pairs can all belong to such a null set.

**R4.** Near a center the coefficient of a high power in a child
polynomial can vanish. The inverse polynomial has constant 1 and the
scaled polynomial has a fixed nonzero leading term. These keep the
two preparations well-defined after shrinking. Branches need only
be chosen on a further open set to exclude an analytic identity,
so the proof includes multiple outputs and empty sets. The
sublevel estimate separates constant-degree slices before division
by the degree. A primitive integer direction gives only $O(N)$
parallel lines meeting the square. A finite cover makes the exponent
and constants uniform for fixed term size.

**R5.** The proof was checked again after resolving the case of
a power of 2 in the denominator. The Fourier calculation clears
denominators before evaluating the formal congruence at a root of
unity. A common power brings all the independent units into the
range of Kaufman's theorem, with field degrees bounded by the
original field degree. The Galois action on the scalar factor
leaves the group factor alone. Nonprincipal imprimitive characters
also have nonzero $L(1,\chi)$. The maximal conductor argument
uses a primitive even character with parity adjustable at an odd
prime square. In a two-class fiber, equality modulo 8 forces the
same number of terms of the opposite sign in both classes. The
last possible matching would identify the two odd entries, which
must occupy different classes. This closes the dyadic denominator
case for odd $p$. The factor $2Dt^4p^\mu$ in the derivative formula
comes from differentiating $W(t^2)$ and dividing by $t$.

### Scope at small primes

All five results concern $p\ge5$. At $p=2,3$ the [level law](RectangularBoxLevelLaw.md)
already supplies $\mu=2,4$ respectively, with $W=1$. Zero sides are
excluded. No nonconstant $W$ is known in the range covered by
[Booker et al., Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4)
and the [additional harmonic checks](RectangularBoxValuations.md#the-theorem).
The latter rule out $p^3\mid H_2$ at both Wolstenholme primes below
$10^{11}$. We used the published search and recomputed the two
harmonic residues. The results here require no assertion about
the existence of higher-order primes.

## Reproduction

Run from the repository root with Python 3.10 or later and assertions
enabled.

```sh
python3 verification/related/rectangular_box_full_shift.py 7 2 3 5
python3 verification/related/verify_rectangular_box_full_shift.py
python3 verification/related/verify_rectangular_box_rational_derivatives.py
```

* The [inverse](../verification/related/rectangular_box_full_shift.py)
  recovers 7 and $(2,3,5)$ from 150 poles. Its
  [checker](../verification/related/verify_rectangular_box_full_shift.py)
  covers 238 inversions over 62,746 poles, 16 common-power cases,
  malformed inputs, four rank tests and 48 coefficientwise identities
  modulo $p^{14}$.
* The [derivative checker](../verification/related/verify_rectangular_box_rational_derivatives.py)
  covers 1,095 comparisons modulo $p^{10}$, including 88 positive
  rational cases, and 4,200 dyadic fiber tests among the checks of
  the residue-class arguments.

The functional independence, uniform counting and transcendence
claims depend on the proofs. Finite numerical checks cannot certify
them or divergence for a fixed coefficient.
