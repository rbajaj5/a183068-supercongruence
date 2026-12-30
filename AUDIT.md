# Audit log

This file records machine-assisted audits of the exact public proof text.
An audit is evidence about a draft, not peer review or formal verification.

All future all-prime audits also apply the repository's
[dyadic audit policy](DYADIC_POLICY.md). A report that checks only odd primes
does not certify an all-prime theorem; it must identify the binary
normalization, scaling sign, first-level boundary, and any required
cancellation.

## Exceptional integer pairs, December 30, 2026

The [RECTBOX-S audit](related-results/RectangularBoxExceptionsAudit.md)
checks the polynomial families in the exact count, finite intersection
with algebraic curves for a prescribed nonzero root, and the uniform
bound for short roots and whole coefficient lists. The direction
test and rank argument have explicit hypotheses. Individual exceptions
at a fixed integer box remain open.

## Full rational MacMahon shift, December 30, 2026

The [RECTBOX-R audit](related-results/RectangularBoxFullShiftAudit.md)
checks reconstruction, independence of translates and individual
coefficient functions, a bound for short expressions at integer
inputs, and the nonvanishing of the derivative at nonzero rational
inputs. The integer estimate allows isolated exceptions. Divergence
at a prescribed box remains open.

## Exact MacMahon recurrence, December 30, 2026

The [RECTBOX-M audit](related-results/RectangularBoxRecurrenceAudit.md)
checks the rational first difference, coefficient calculation, rational
root exclusions, translate bounds and finiteness on each fixed rational
grid. A modified recurrence preserves pole sums and every level valuation
while giving an elementary linear factor. Divergence for an individual
nonzero lower coefficient of the genuine polynomial remains open.

## Elementary expressions at all precisions, December 30, 2026

The [RECTBOX-U audit](related-results/RectangularBoxExpressionAudit.md)
checks the [finite tests and unbounded criterion](related-results/RectangularBoxElementaryValues.md)
and the [perturbation theorem](related-results/RectangularBoxPerturbation.md).
Review clarified the effective inputs for the latter. The undecidability
result applies to arbitrary computable families. The genuine fixed-box
question remains open. The separate mixed exponential criterion assumes
the stated transcendence input.

## Individual coefficients at a fixed box, December 30, 2026

The [RECTBOX-P audit](related-results/RectangularBoxFixedAudit.md)
checks the [zeta formula, root exclusions and bounded algebraic test](related-results/RectangularBoxFixedValues.md).
Two reviews caught an exponent problem in the gamma multiplication
step. The corrected formula and the counterexample to the original
choice are covered by regression tests. The general question of
elementary values at a fixed box remains open. Only the extension in
Section 6 assumes a recent transcendence claim.

## Elementary formulas for the box polynomial, December 30, 2026

Two independent AI-assisted reviews of [RECTBOX-E](related-results/RectangularBoxElementaryBarrier.md)
checked the shift equation, excluded line directions, local branch
selection and differential argument. The [audit](related-results/RectangularBoxElementaryAudit.md)
records the prior work, small-prime boundaries and six passing checkers.
The proof identifies the individual coefficient when $d=m+1$. The
arithmetic of that value at one fixed box is a separate question.

## Rectangular box polynomial coefficients, December 30, 2026

The [RECTBOX-C audit](related-results/RectangularBoxCoefficientAudit.md)
checked the [finite formulas](related-results/RectangularBoxCoefficients.md)
and the [conditional obstruction](related-results/RectangularBoxRationalObstruction.md)
independently. The sampling, interpolation and determinant checks passed.
The obstruction concerns rational dependence on the sides under extra
hypotheses. The subsequent RECTBOX-E audit addresses the larger class
of elementary functions of the sides.

## Rectangular box valuations across levels, December 30, 2026

The [RECTBOX-L audit](related-results/RectangularBoxLevelAudit.md)
checked the [level formula](related-results/RectangularBoxLevelLaw.md),
the uniform degree bound and the precision required to evaluate the
polynomial. The second coefficient was needed in 66 of 75,984 tested
residue classes. Centered series and constructed polynomials exercised
nonconstant cases. No higher-order prime is asserted.

## Exact rectangular box valuations, December 30, 2026

The [RECTBOX-V audit](related-results/RectangularBoxValuationAudit.md)
checked the [proof](related-results/RectangularBoxValuations.md), including
the denominator bound after dividing by the shape factor, the first
doubling and the finite stopping rule. All 14,196 modular valuations
agreed. Independent factorial calculations gave order 5 for the first
unit cube lift at both 16,843 and 2,124,679. The last branch is proved
without exhibiting a prime that requires it.

## Rectangular boxes at every prime, December 30, 2026

The [RECTBOX-4 audit](related-results/RectangularBoxAudit.md) found no
proof-level defect in the [rectangular box argument](related-results/RectangularBoxFourthPower.md).
The revised text makes the first lift at 2 explicit. All 14,196 count
congruences passed. The 560 quotient exceptions match the predicted
all-odd dyadic case. The audit records earlier proofs of the count theorem.

## Exact-text audit, July 26, 2026

The second audit reported **no proof-level errors** and independently checked:

- 86 instances of the main congruence, including selected cases with $r=3$;
- the floor identity in Lemma 1 by hand and on 3,000 randomized
  configurations;
- the valuation bound in Lemma 1 on 385 systematic cases;
- Lemma 2 on 5,006 cases for $p=2,3,5$ and $s=0,1,2$;
- Lemma 3 on 334 cases; and
- the constant-term representation for $n=1,2,3$ by exact Laurent arithmetic.

### Correction made

The proof formerly said that finite tests found the exponent in Lemma 2 sharp
for each of $p=2,3,5$.  The audit reproduced sharpness for $p=3,5$ and for
$p=2$ at $s=0$, but not for $p=2$ with $s\ge1$.  In the latter range its
finite search attained $3s+2$, one power stronger than the lemma's stated
$3s+1$ bound.

The theorem and its proof use only the weaker one-directional bound, so this
changes no theorem.  The sharpness sentence in `PROOF.md` has been narrowed.

### Expository repairs made

- stated explicitly that a product of units congruent to $1$ modulo $p^m$
  remains congruent to $1$ modulo $p^m$;
- added Straub's companion paper on multivariate Apéry supercongruences; and
- replaced set braces in inline mathematics by `\lbrace` and `\rbrace` to
  avoid a Markdown rendering ambiguity.

### Remaining review obligations

- conventional specialist review;
- an independent literature-priority search; and
- formal verification, if pursued separately.

## Landau-depth internal recheck, July 26, 2026

A repository survey identified
`related-results/LandauDepthSupercongruenceSynthesis.md` as the highest-value
next target, but explicitly accepted the note's claims rather than auditing
them. A separate internal line-by-line recheck was therefore performed.

### Proof obligations rechecked

- the active-level identity obtained from Legendre's formula;
- the exact transfer budget
  $d(r-1-s)+3(s+1)-\varepsilon_p$;
- both branches of the generic transfer theorem;
- the residue and uniform-divisibility compensation at $p=2,3$;
- the closed Landau fiber of the two-parameter family; and
- the divisibility arguments used by the quadratic and cubic corollaries.

No proof-level error was found. This was an internal machine-assisted recheck,
not an independent audit.

### Checker strengthened

The checker formerly compared the closed Landau-fiber formula with the same
formula. It now computes one side directly from the defining floor sum. It
also verifies:

- 21,420 active-level decompositions against direct Legendre valuations; and
- 1,386 generic and compensated termwise transfer bounds before summation.

Together with the existing family and divisibility checks, the Landau checker
now performs 79,983 exact checks.

### Priority boundary

Targeted searches located the broader factorial-ratio and sporadic-sequence
frameworks already cited in the note, but did not locate the exact
small-prime deficit formula or the displayed two-parameter all-prime
families. Absence from those searches is not a priority determination.
