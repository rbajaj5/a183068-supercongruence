# Audit of the coefficient formulas and rational obstruction

**Verdict · Audited drafts, December 30, 2026.** The
[finite formulas](RectangularBoxCoefficients.md) determine the exact
content and degree, and every chosen residue of the prepared polynomial.
The [conditional theorem](RectangularBoxRationalObstruction.md) rules
out rational formulas on a specified domain. Separate AI-assisted
reviews of the two proofs found no proof-level error. Specialist
review remains open.

**Scope.** When $d=0$ the exact polynomial is 1. At positive degree the
determinants give all digits by a finite formula for each position.
The subsequent [full coefficient criterion](RectangularBoxElementaryBarrier.md)
addresses elementary functions of the sides. The rational obstruction
makes no claim about irrationality of any individual value or the
existence of a higher-order prime. No priority claim is made.

Run the [reproducible checks](../verification/related/verify_rectangular_box_coefficients.py)
from the repository root using Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_coefficients.py
```

## Prior work

- [Bala's conjecture](https://oeis.org/A352656), the [known proofs](RectangularBoxAudit.md)
  and [Epstein's logarithmic expansion](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L154-L204)
  concern the count congruence and its refinement. The
  [previous level theorem](RectangularBoxLevelLaw.md) constructs $G$,
  bounds its preparation degree, and already determines $\mu,d$ from a
  finite harmonic truncation. Formula (2) expresses them using ordinary
  box counts, and (4) gives the coefficient residues directly.
- [Aebi and Cairns, Theorem 2](https://ems.press/content/serial-article-files/45540#page=2)
  state the equivalence, for primes at least 7, of the inverse-square
  condition and the binomial congruence modulo $p^5$.
  [McIntosh, p. 387](https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7144.pdf#page=7)
  conjectured that this stronger case never occurs. The two
  [classical Wolstenholme primes](https://arxiv.org/pdf/2101.11157#page=4)
  have inverse-square order exactly 2, as checked in the
  [valuation audit](RectangularBoxValuationAudit.md#reproducible-checks).
- [Morin, Theorem 15.8 and Corollary 15.10](https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf#page=58)
  give division and preparation on the closed disc.
  [Kedlaya and Mikami, Lemma 1.2](https://arxiv.org/pdf/2503.18183#page=2)
  gives a relative formulation. The linear system in the determinant
  proof is related to the [Padé coefficient equations, DLMF 3.11.23](https://dlmf.nist.gov/3.11.E23).
  Here the numerator is monic, and there is a proof that the remaining
  coefficients vanish at the requested precision. No invertibility of
  the constant coefficient of $G$ is needed.

The search covered OEIS, GitHub, arXiv full text, journal sources and
general web results. It combined MacMahon, plane partitions, A352656,
A352657, higher Wolstenholme primes and harmonic sums with restricted
series, closed-disc Weierstrass preparation, Toeplitz determinants,
Padé equations and polynomial coefficients. No previous source for this
specific sampling bound or the conditional rational obstruction was
identified. This does not establish that an equivalent argument is absent.

## Independent proof checks

1. **Evaluation.** With the common $p$-power removed, scaling the
   primitive box by $i$ scales $D$ by $i^4$. The logarithm has argument
   $P(pi)/P(i)^p$ and the series variable is $i^2$. Exponentiation
   multiplies $G$ by a restricted unit reducing to 1. Omitting $i^4$
   or ignoring the smaller count's valuation can change a sample.
   The small primes inherit $W=1$ and $\mu=2,4$ at 2 and 3 respectively.
   The first doubling of the unit cube still gives quotient order 2
   and difference order 4.
2. **Interpolation.** Distinct squares give the content because the
   reduction degree is strictly less than $K$. At larger precisions
   the nodes may collide modulo $p$. Remainder by a monic polynomial
   preserves integrality even then. For each sample the code retains
   the extra digits lost to its own Lagrange denominator, combines
   the numerators over a common power of $p$, and divides only at
   the end. The proof distinguishes the scales needed for content
   from those needed for a given coefficient precision.
3. **Size and indexing.** The logarithm and its exponential quotient
   both have coefficient bound $\min(2j+4,j+K+3)$. This gives the
   stated cutoff even when $\mu=p-1$. Deleting row zero and column
   $j$ in the inverse calculation gives total index excess $j$,
   hence the cofactor bound. At precision one the determinant has
   size one. Replacing the first row then divides each reduced
   coefficient by the leading coefficient, as expected.
4. **Conditional obstruction.** The independent review checked the
   large-index bounds, including the Frobenius cancellation at
   $k=(p-1)/2$, and the comparison of the two power sums on $M=0$.
   At the critical scaling, the minimum is attained in a finite range.
   A surviving term on the quadric supplies a unit leading coefficient
   in the reduced equation.
5. **Rational identities.** Taylor expansion of the completed
   localization is injective by reducing a first nonzero coefficient
   layer. For each Laurent exponent the substituted coefficients
   converge individually. Scaling the exact identity before reducing
   preserves the rational relation if it exists. Its reduction would give
   a nonzero rational function vanishing at infinity. Integrality over
   the polynomial ring forces a polynomial, which cannot do that. The revised text
   explicitly distinguishes the scaling element and the uniformizer.

## Reproducible checks

All checks passed. Some ranges overlap.

| Method | Range | Results |
| --- | --- | ---: |
| Count samples versus the harmonic shortcut | Sorted positive sides through 6 and the nine primes from 5 through 31 | 504 boxes |
| Full integer counts versus modular samples | Sorted positive sides through 3 at 5, 7 and 11, scales 1 through $K$ | 70 samples |
| Interpolation versus exponentiating the earlier moment expansion | $(1,1,1),(1,2,4),(1,1,18)$ at 5, 7, 11 and 13 with 5, 7, 10, 13, 18 and 22 digits | 72 comparisons |
| Determinants versus the earlier iterative lift | Constructed series at 7, 11, 13 and 17 satisfying the coefficient bound, at 1, 2, 4 and 7 digits | 248 comparisons |
| Nonvanishing on the quadric by Newton recurrences | Each prime from 11 through 151, every $2\le j\le(p-5)/2$ | 1,093 pairs |

The checker also covers both classical Wolstenholme primes, small
primes, common scaling, invalid inputs and a constructed repeated root
with a zero root. To test positive degree using ordinary counts we
centered the sampled series at $T=(p+1)^2$, subtracting $B((p+1)^2)$
from every value. This changes the polynomial. The results below are
for the centered series only.

| Prime | Box | Content | Degree | Tested precisions |
| ---: | --- | ---: | ---: | --- |
| 7 | $(1,1,1)$ | 6 | 1 | 1, 2, 4, 8, 10, 14 |
| 11 | $(1,1,18)$ | 8 | 2 | 1, 2, 4, 8, 10, 14 |

Each result agreed with preparing the centered exponential of the
independently computed logarithm. These examples exercise cancellation,
including at colliding nodes. No actual prime satisfying the hypotheses
of the rational obstruction was tested.
