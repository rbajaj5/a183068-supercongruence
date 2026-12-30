# Audit of the MacMahon recurrence and coefficient tests

**Verdict · December 30, 2026.** The [recurrence and calculation](RectangularBoxMacMahonRecurrence.md),
[rational exclusions](RectangularBoxRationalDilations.md),
[translate bounds](RectangularBoxRootTranslates.md) and
[finiteness theorem](RectangularBoxBoundedDenominators.md) are
unconditional proof drafts. Separate AI-assisted reviewers checked
the mathematical text independently of its authors. This is an
internal audit. Specialist review remains open. These are structural
follow-ons to RECTBOX-P and U. No priority claim is made.

**Unresolved.** Does the minimum size $C_p(w,n)$ diverge for every
nonzero lower coefficient of the actual $W$ at a fixed integer box?
The rational difference determines the analytic function, and the
calculation recovers the coefficients to arbitrary precision.
No lower bound growing without limit has been obtained for such a
coefficient. Nor have we produced an elementary expression for one.

## Prior work

The search covered arXiv full text and abstracts, journal sources,
university notes and general web results. Queries combined MacMahon,
plane partitions, A183068, Wolstenholme primes, rational dilations,
bounded denominators, $p$-adic zeros, multiple log-gamma differences
and distribution, differential transcendence under shifts, polygamma
values, Mahler expansions and Newton power sums. We also checked the
[earlier evaluation search](RectangularBoxFixedAudit.md#prior-work)
and [expression search](RectangularBoxExpressionAudit.md#prior-work-and-what-it-settles).
I found no prior proof of the requested divergence or of the full set
of box-specific exclusions below. Work indexed under different names
may have been missed.

* [Kamano, Section 5](https://www.impan.pl/shop/publication/transaction/download/product/83623#page=11)
  treats multiple $p$-adic log-gamma functions. The first and second
  summations in M3 fit these recurrences after accounting for the
  index shift. [Finat, equation (7)](https://arxiv.org/pdf/1702.04200#page=2)
  records the distribution law for Morita's logarithm. M3 derives
  the weighted version and the constants explicitly.
* [Adamus](https://arxiv.org/abs/2109.11448) proves differential
  transcendence of Morita's $p$-adic gamma function. The implication
  from an algebraic dependence of additive difference solutions to
  a rational difference is classical. See
  [Dreyfus and Hardouin, Lemma C.11](https://arxiv.org/pdf/1902.10558#page=39).
  M1a gives the short proof for the fixed box and checks the surviving
  pole after summing over its sides. Neither a theorem for the outer
  function alone nor a theorem for the assembled function gives
  non-elementarity of a specified value.
* [Kawashima and Poëls](https://arxiv.org/abs/2410.06789) study
  linear independence for Diamond's polygamma values and families of
  Hurwitz zeta values. Linear independence of particular special
  values does not exclude all exponential, logarithmic and algebraic
  expressions for a coefficient of a prepared factor.
* M2 uses classical [Mahler interpolation](https://kconrad.math.uconn.edu/blurbs/gradnumthy/mahlerexpansions.pdf),
  [closed-disc Weierstrass preparation, Corollary 15.10](https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf#page=59)
  and [Newton's identities](https://www-users.cse.umn.edu/~garrett/m/algebra/notes_2023-24/girard-newton.pdf).
  The proof supplies explicit error bounds for both truncations.
* M5 uses the [prime number theorem for fixed arithmetic progressions](https://kskedlaya.org/ant/chapter-5.html)
  only on intervals with fixed positive relative length. The
  [independent statement in Rudnick's notes](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)
  also suffices. There is no assumption of a uniform prime estimate
  for increasing denominators.
* [Booker, Hathi, Mossinghoff and Trudgian, Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4)
  give the only two Wolstenholme primes below $10^{11}$. At $16{,}843$
  and $2{,}124{,}679$, the [valuation calculation](RectangularBoxValuations.md#the-theorem)
  gives $H_2/p^2\bmod p$ equal to $13{,}520$ and $500{,}305$,
  respectively. Thus every box in that prime range has $W=1$.
  This uses the published search and a further harmonic calculation.
  The proofs here are independent of the search.

## Exact-text review

* **M1.** The two terms of the derivative of the centered recurrence
  agree with the stated rational difference after $i\mapsto p-i$.
  The auxiliary homogeneous equation starts at $q=1$ without division
  by $q-1$. The constant disappears since $F$ vanishes to order at
  least four. The pole from the total cannot cancel, even with repeated
  smaller sums. In the graded argument the highest derivative with a
  nonzero coefficient has strictly largest pole order.
* **M1b and M4.** The maps on the two spaces of relations have
  one and two coordinates, respectively. The hypotheses on $t$
  are essential. For the reverse size inequalities the branch outputs
  lie in a finite extension. The derivative and leading coefficient
  have stable orders once the input error exceeds the indicated
  thresholds. Scaling the polynomial before using a root node accounts
  for the nonunit leading coefficient. The proof allows repeated
  copies of one branch. These rank and size bounds rely on the
  arguments in the notes.
* **M2.** The factorial cancellation leaves $1/i$. The guard digits
  cover both $D$ and $2j+4$, even when sides or their total have large
  $p$-parts. In (5) the differentiated numerator counts as one of the
  factors. The positive Laurent terms disappear only after reduction
  to finite precision and taking sufficiently many factors. The last
  division in (6) is safe because $d\lt p$. At a single precision a
  vanishing residual can arise from several nearby roots. We retained
  the multiple-root counterexample and tested it with the U2 checker.
  The recurrence calculation uses the existing term enumerator only
  for the optional expression test.
* **M3.** The reflection formulas include the shift by one.
  Multiplying $t$ by $p$ preserves the two fractional patterns.
  The auxiliary sum for the unit indicator removes the unknown
  constants in duplication and triplication. In the dyadic denominator
  case the final exponent is strictly negative. In triplication the
  extra exponent of 3 is $(p-1)/16$, with positive sign. The independent
  review also compared the log identities with finite products.
* **M4.** The signed degrees cancel in the second difference. The
  endpoint error integral remains finite at $t=\pm1$ since the kernel
  vanishes linearly. The bound for the signed error uses four times the
  unsigned majorant by positivity of $pK_k-K_{pk}$. The two triples in
  a set of five use the same complex embedding. The denominator test
  needs a nonempty set of divisible sums with one sign. The case of
  all four signed entries odd supplies exactly this at 2.
* **M5.** The affine constants need only span a finite dimensional
  rational space. The basis used for prime support is chosen among
  the logarithms of actual rational products. Two primes from one
  fixed class give the same index sets and isolate the intercept.
  Removing multiples of $p$ uses only a finite chain for each point.
  The jump identities become simultaneous since there are at most
  $2^7$ subsets and the residues were fixed first. Keeping the
  unscaled $S_i$ in (4), alongside the limiting identity (5), is
  necessary for vanishing limiting sides. The review checked all
  six cases, including the use of P2 in the last one. The summary
  now specifies that the grid lies in $\mathbb Z_p^3$. This is a
  proof of finiteness with no effective bound or enumeration.
* **M6.** At $(1,1,1/2)$ the product has one cell. The logarithm
  correction exactly kills the value there. Its first term creates
  a unit linear coefficient after normalization. Every higher term
  disappears modulo 7 after normalization. We clarified that $B(0)=0$
  while $\Delta B(0)\ne0$. The example preserves the sums of principal
  parts over each orbit, while changing the actual right-hand side.
  The genuine coefficient question survives this example.

### Boundaries

The new identities are stated at $p\ge5$. Divisibility by 2 in
M3 and M4 concerns a separate ordinary prime valuation of a rational
product. For a box at $p=2$ or 3 the [level law](RectangularBoxLevelLaw.md)
already gives $\mu=2$ or 4 respectively and $W=1$. There is no
target coefficient there. The calculator returns those cases before
using the recurrence. Zero sides have constant count 1 and are
outside the positive-box normalization.

### Reproduction

Run from the repository root with Python 3.10 or later and assertions
enabled.

```sh
python3 verification/related/verify_rectangular_box_recurrence.py
python3 verification/related/verify_rectangular_box_rational_dilations.py
python3 verification/related/verify_rectangular_box_root_translates.py
```

| Checker | Passing comparisons |
| --- | --- |
| [Recurrence](../verification/related/verify_rectangular_box_recurrence.py) | 32 coefficientwise shifts, 192 comparisons with the earlier level series, 288 synthetic Laurent extractions, 6 centered controls, 2,565 polynomial exclusions, M6 through 16 digits and ten levels |
| [Rational dilations](../verification/related/verify_rectangular_box_rational_dilations.py) | 1,616 duplication and 128 triplication instances with exact auxiliary identities and logarithms compared after exponentiation modulo $p^{10}$ |
| [Translates](../verification/related/verify_rectangular_box_root_translates.py) | 27 factor tables, 120 recurrences, 180 complex squared norms by integer comparison, 180 half-integers, 165 triple identities |

Positive degrees in these checks come from synthetic or modified series.
The ten earlier rectangular-box checkers were also rerun, including
the harmonic computations at both exceptional primes. The published
search over primes below $10^{11}$ was not repeated.
