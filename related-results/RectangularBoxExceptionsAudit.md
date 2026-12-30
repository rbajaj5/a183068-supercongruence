# Audit of the exceptional pairs in R4

**Verdict · December 30, 2026.** We can remove the linear term for
one nonzero root in the original expression grammar. We cannot
exclude a match at one specified integer pair. The proof notes
below are audited drafts. Reviewers working independently of the
authors checked the arguments in the texts, with two separate
reviews of S3. These were AI-assisted internal reviews. External
specialist review remains open. All results here are structural
follow-ons to RECTBOX-R. No priority claim is made.

| Result | Conclusion | Boundary |
| --- | --- | --- |
| [S1](RectangularBoxExceptionalPairs.md#2-the-exact-count-at-every-degree) | At fixed size, every positive power in the exact count comes from a polynomial family. Linear growth requires an arithmetic progression on a line. | Does not preclude such progressions in general. |
| [S2](RectangularBoxRootLines.md) and [S3](RectangularBoxRootCurves.md) | At fixed nonzero first side and nonzero root, every algebraic curve meets the locus in finitely many points. | The curve is fixed. Finiteness over all pairs does not follow. |
| [S3b–d](RectangularBoxExceptionalPairs.md#3-when-there-is-one-nonzero-root) | For any $\varepsilon>0$, at most $O(12^sN^\varepsilon)$ pairs have a short nonzero root or an entire coefficient list of total size at most $s$. The single coefficient case follows if $d-m=1$. | The grammar has only $0,1$ as leaves. The height threshold and the Haar estimate have different quantifiers. |
| [S4 and S4a](RectangularBoxReductionAtInfinity.md) | Two reduction tests give $O(\sqrt N)$ per coefficient at fixed size, improved to $O_\varepsilon(N^\varepsilon)$ for unit values, the nonzero constant term or indices passing S4a. | Global tests on the side polynomials are required. |
| [S5 and S5a](RectangularBoxCoefficientRank.md) | A rank condition at one box suffices for every lower coefficient from $m$ onwards. Independence on affine arguments holds as functions. | The arithmetic rank condition is unproved. |

## The gap at one box

Write $X_s$ for the pairs having a nonzero exact match through
size $s$ on the ball of S1. For a fixed pair the [finite-branch
criterion](RectangularBoxElementaryValues.md#4-the-unbounded-criterion)
requires exclusion from **every** $X_s$. A singleton can occur in all
of them without contradicting any estimate above. Even ruling out
every algebraic arc only constrains the possible size and geometry
of the sets. At higher degree an elementary symmetric combination
can be elementary without any of its constituent roots being
elementary. S5 gives a concrete cancellation example. There is
no demonstrated such example for $W$.

The estimates here count **exact** agreement. At a specified finite
precision the [R4 error term](RectangularBoxSparseExpressions.md)
still matters. For one fixed height cutoff and size there are
only finitely many pairs and outputs, so the counts of matches to
nonzero targets stabilize as the precision grows. This gives no
uniform stabilization rate in height. The almost-everywhere result
allows every ordinary integer pair to be exceptional.

## Prior work

We searched arXiv abstracts and full text, journal and university
sources, Hexagon, and general web results, and compared the
[full-shift audit](RectangularBoxFullShiftAudit.md#prior-work) and
[fixed-value audit](RectangularBoxFixedAudit.md#prior-work).
The queries included A183068, rectangular plane partitions, MacMahon
recurrences, higher-order Wolstenholme primes, integral points on
affine curves, $p$-adic subanalytic counting, rigid analytic
parametrizations, Volkenborn integrals, Berkovich curves, log-gamma
functions and independence of shifts and special values. We found
no source settling the required fixed-value divergence, or already
giving the fixed-root curve exclusion for this box series. Different
terminology or unindexed work could conceal closer matches.

* [Cluckers, Comte and Loeser, Definition 4.1.4 and Proposition 4.1.5](https://arxiv.org/pdf/1404.1952#page=39)
  provide uniform covering by blocks for integer points in definable
  families over $\mathbb Q_p$. We use this theorem after removing
  the algebraic pieces in S1, or excluding them in S3. Compare
  [Binyamini and Kato](https://arxiv.org/abs/2203.10530) on
  rigid analytic counting and [Pila](https://people.maths.ox.ac.uk/pila/alcurves.pdf#page=1)
  on algebraic curves. The semialgebraic step uses
  [Macintyre's theorem as discussed by Denef](https://library2.msri.org/books/Book39/files/denef.pdf#page=4).
* [Bilu, Fuchs, Luca and Pintér, Theorem S](https://real.mtak.hu/10012/1/dectcf50305.pdf#page=8)
  give the precise version of Siegel's theorem needed here, including
  the two real conjugate points at infinity. See also the
  [genus-zero criterion](https://stacks.math.columbia.edu/tag/0C6U)
  and [Dirichlet's unit theorem](https://wstein.org/books/ant/ant/Ch8.html).
  The count in S1 uses periodicity and one-variable uniqueness
  after the one-pole parametrization.
* For the moments and the distinction between translated and
  untranslated averages, see [Lai and Sprang, §2](https://arxiv.org/pdf/2306.10393#page=7).
  The [structure of analytic curves](https://sites.lsa.umich.edu/sdpayne/wp-content/uploads/sites/1450/2025/08/StructureOfNonarchimedeanCurves.pdf#page=10)
  of Baker, Payne and Rabinoff and [Temkin's affinoid facts](https://arxiv.org/pdf/1010.2235#page=11)
  justify the domain and uniqueness arguments. The particular
  Wronskian, two residue constraints and carry contradiction are
  derived in S3.
* The additive shift argument in S5a is related to
  [Dreyfus and Hardouin, Lemma C.11](https://arxiv.org/pdf/1902.10558#page=39)
  and to [discrete residues](https://arxiv.org/abs/2402.07328).
  S5a includes its own proof for the forms in question. Compare
  [Adamus](https://arxiv.org/abs/2109.11448) for differential
  transcendence of Morita's gamma function.
* The recent preprints of [Price](https://hexagonmath.org/2612.10632v1)
  and [Baker](https://hexagonmath.org/2612.11489v1) concern Morita
  gamma at rational arguments. The [$p$-adic Schanuel manuscript](https://github.com/openai/math/blob/main/preprints/The-p-adic-Schanuel-conjecture-December-11-2026/README.md)
  concerns the exponential. We found no implication to the rank of
  these particular roots of a prepared series over the entire
  elementary field. No result from these manuscripts is assumed.

## Independent checks and changes

**S1.** Preparation is local in both side variables. Shrinking the
transverse radius after the main radius controls the lower powers.
Monicity makes exceptional slices finite. A Bézout identity over the
one-variable fraction field then leaves only finitely many candidate
algebraic curves, independently of the height and error exponent.
The rational-basis step only enlarges the cover. On each retained
curve the match condition is imposed again. The text discards
singular points before using the normalization. With two poles the
bounded gcd and the real height bound are both needed to count units.
With one pole the bounded parameter denominator, periodic integrality,
local analyticity and the two tails give the power and its constant.
Birationality prevents an unaccounted factor in the main term.

**S2.** We checked the centered rational shift from its first
difference, including the second moment of the triangular weights.
Each moving argument gets its own shift, which allows irrational
slope ratios. After the formal operator cancellation the coefficient
of $q^{-3}$ is independent of all the chosen steps. It is nonzero
in each of the four slope cases. The three lines in the divisor
require a derivative before cancellation.

**S3.** Both reviews checked the factor $p^2$ in $f'$ and the
compact-subannulus estimate for the Volkenborn averages. Preimages
of the deleted compact sets consist of classical points. Paths
through the skeleton still connect the remaining domain. The
Wronskian continues just the needed combinations of primitives.
Their derivatives have zero Laurent residue. For the second identity
the terms involving $dB_j$ cancel by (4), so no primitive of an
individual kernel on an annulus is presumed. This also avoids
truncating its negative Laurent coefficients. The two conic
centers are incompatible when $c\notin\mathbb Q_p$. In the other
case the residue classes require their **least nonnegative**
representatives. The 17 points are chosen once, before taking
$n$ large. The agreeing carry pattern may change with $n$.
Each resulting integer has absolute value at least $p^n-1$.
Finiteness on the closed bidisc follows on the finite normalization.
The application to preparation is stated for primitive triples in
$\mathbb Z_p^3$.

**S3b–d.** A fixed root in an extension is encoded by a monic
polynomial over $\mathbb Z_p$, of degree bounded by $d-m$.
This keeps the parameter family over $\mathbb Q_p$. For the full
list only integral tuples with nonzero first coordinate can occur.
Weighting the trees by the product of root degrees replaces the
coarser U4 estimate by a bound from the value of the generating
series at $1/12$. Independent recalculation gave $539/1350\lt 2/5$
for the upper endpoint after one iteration. The precision estimate
uses a summable geometric tail, then the local inverse argument.
It is separate from the count by ordinary height.

**S4.** Reduction of the highest visible pair of coefficients gives
a projective direction over $\mathbb F_p$ even with ramified scaling.
The numerator degree bound is saturated under division by $\pi$,
and long division by the monic reduction respects it. A unit
denominator at the center gives injectivity in the formal expansion
at every precision. The degree comparison at arbitrary precision
requires preservation of the path degree. The review identified a
further case when degree drops. A nonzero constant $w_0$ would force
a constant unit factor at $T=0$, contrary to its reduction. We added
that argument and checked the two explicit direction polynomials,
including the removable factors.
In S4a the common power of $p$ divides the initial segment of
the prepared coefficients because $V_0$ is a unit. Dividing by
that power before reduction modulo the uniformizer preserves the
nonzero leading term of degree $2jh$. The conditional degree-two
example retains the global test for the tail.

**S5.** The leading symmetric polynomials are evaluated at a rational
vector off finitely many hyperplanes. Positivity is used only in
$\mathbb Q$. Repeated square roots therefore cause no problem, and
the transformation for the first $s$ classes is triangular with
unit diagonal after the signs are removed. In S5a the maximal
multiplier has a unique extreme pole among the relevant highest
derivatives. For other slopes, disc-preserving translations admit
a progression avoiding all forbidden rational offset differences.
The count of independent derivatives survives passage to primitives.
Specialization to a zero of the box relation introduces actual
dependencies, so this does not establish the arithmetic hypothesis.

## Boundaries and reproduction

All box claims above use $p\ge5$ and positive integer sides for
arithmetic conclusions, with the common $p$-power removed. At
$p=2,3$ the polynomial is 1 by the [level law](RectangularBoxLevelLaw.md).
Zero sides give no such normalized box. We exhibit no prime with
$d>m$. The search of [Booker, Hathi, Mossinghoff and Trudgian,
Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4) and the
[additional harmonic calculation](RectangularBoxValuations.md#the-theorem)
give $W=1$ below $10^{11}$. We reran the two harmonic checks,
using the published prime search for the range.

Run from the repository root with Python 3.10 or later and assertions
enabled.

```sh
python3 verification/related/verify_rectangular_box_root_lines.py
python3 verification/related/verify_rectangular_box_root_curves.py
python3 verification/related/verify_rectangular_box_exceptions.py
```

* The [line checker](../verification/related/verify_rectangular_box_root_lines.py)
  passed 72 shifts, 1,440 line cases and 12 boundary tests.
* The [curve checker](../verification/related/verify_rectangular_box_root_curves.py)
  passed 324 primitive identities, 11 patterns for the conic centers,
  684 finite averages, 133,880 carry identities and 360 tests with
  17 points.
* The [other finite checks](../verification/related/verify_rectangular_box_exceptions.py)
  passed 1,176 weighted forest counts through size 48, 20 actual
  output tables, 500 polynomial division tests, 8,504 projective
  direction checks at primes from 11 to 199, 1,136 nonunit tests
  on synthetic paths with degree loss and 330 symmetric coefficient
  controls.

All 15 earlier rectangular-box checkers also passed. The new
checks use exact finite models of proof steps. They cannot certify
analytic continuation, the counting theorems, independence or
non-elementarity at an integer box.
