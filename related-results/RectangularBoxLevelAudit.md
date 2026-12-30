# Audit of the rectangular box level formula

**Verdict · Audited draft, December 30, 2026.** For a fixed prime and
positive starting box the [level formula](RectangularBoxLevelLaw.md)
expresses both valuations using one polynomial independent of the
iteration number. For $p\ge5$ its degree is at most $(p-5)/2$.
At 2 and 3 the previously proved constant cases apply. Separate
AI-assisted reviews of the mathematics and implementation found no
proof-level defect. Conventional specialist review remains open.

The closed form has $p$-adic parameters. It does not supply elementary
values of every root as a function of the prime and box. Each requested
level is decidable by computing the polynomial to sufficient precision.
The existence of a higher-order Wolstenholme prime is not assumed or
proved. No priority claim is made.

Run the [checker](../verification/related/verify_rectangular_box_levels.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_levels.py
```

## Prior work

- [McIntosh, *On the converse of Wolstenholme's theorem*, pp. 385–387](https://doi.org/10.4064/aa-71-4-381-389)
  discusses the harmonic criterion and [conjectures on p. 387](https://matwbn.icm.edu.pl/ksiazki/aa/aa71/aa7144.pdf#page=7)
  that no prime satisfies the binomial congruence modulo $p^5$.
  In the range $p\ge7$ this is exactly the condition $p^3\mid H_2$
  considered here. The [two classical examples](https://arxiv.org/pdf/2101.11157#page=4)
  satisfy the congruence modulo $p^4$ and fail at $p^5$, as the
  [earlier residue checks](RectangularBoxValuationAudit.md#reproducible-checks)
  show.
- [Andrew R. Epstein, Sections 3 and 4′](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L154-L300)
  develops a logarithmic expansion and evenness for the MacMahon quotient.
  [Bala's conjecture and the earlier general proofs](RectangularBoxAudit.md)
  address the count congruence. The [previous valuation proof](RectangularBoxValuations.md)
  gives a finite calculation per level. We reuse its translated cell
  pairs, shape divisibility and harmonic expansion.
- [Morin, Corollary 15.10](https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf#page=59)
  gives the classical Weierstrass preparation theorem for the closed
  disc. [Miska, Theorem 2.1](https://arxiv.org/pdf/1803.04533#page=5)
  describes local valuation laws for analytic functions around their
  zeros. The reduction to distances from roots is standard. Here the
  box calculations bound the degree uniformly, including at residue
  classes where the first candidate coefficient vanishes.

Searches covered OEIS, GitHub, arXiv full text, journal sources and the
general web. Queries combined A352656, A352657, A008793, MacMahon boxes,
plane partitions and supercongruences with higher Wolstenholme primes,
harmonic sums, analytic zeros, preparation on a closed disc and exact
valuations. No earlier source with this specific box degree bound and
level formula was identified. Equivalent formulations could have been
missed. The literature search does not establish novelty.

## Mathematical audit

1. **Scaling.** Write $(a,b,c)=p^w(x,y,z)$, with $w$ the
   minimum of the three valuations. The argument of the series is
   $p^{2(r-1+w)}$, while $v_p(L)=4(r-1)+v_p(D)$ already includes
   $4w$. The second difference of $B_k$ telescopes twice, leaving the
   third difference with steps $X,Y,Z$. For $k=1,2$ this gives $1$
   and $X^2+Y^2+Z^2+XY+YZ+ZX-1$ after division. The coefficient
   bound holds before substituting a scale, so it controls the whole
   series. At 2 the unit is in $1+4\mathbb Z_2$, with $v_2(2)=1$.
   The first doubling of the unit cube gives orders 2 and 4 for the
   quotient minus one and count difference respectively.
2. **Weights.** For $e=2,4$, the inverse of $u=t^{p-1}$ is
   $1-(u-1)$ modulo $p^2$. Expanding $u^e$ gives the same residue
   for $(e+1-u^e)/e$. The permutation proof kills the sum of
   $ep$th powers. Reflection gives the multipliers $-1$ and $-2$
   modulo $p$ for $S_K/p^2$ and $S_{K-1}/p^2$ relative to their
   respective harmonic residues. The resulting values are $-1/4$
   and $1/12$. At $p=5$ only the first is needed.
3. **Vanishing sides modulo $p$.** The four-entry symmetry uses even
   exponents. When the denominator reduces to zero, substitute only
   after polynomial cancellation. In the three-unit case the vanishing
   inverse sum forces the sum of inverse cubes to equal three times
   the inverse product. For example $p=7$ and $(1,2,4)$ give
   $A_6=30\cdot35\equiv0$ but $A_4=12\not\equiv0\bmod7$.
   The second coefficient is essential to this proof.
4. **Precision and roots.** At $k=K+1$ the extra power from reflection
   pays for the moment denominator. Later terms vanish modulo $p^p$.
   Choose the **last** minimal coefficient to prepare on the closed disc.
   The lift divides by a monic polynomial and one scalar unit. Repeated
   roots pose no extra condition. The valuation at an integer level
   cannot be infinite because the original unit product exceeds 1.
   At every nonzero root the level term eventually becomes constant.
   Zero roots alone contribute to the eventual slope. Positivity of
   $A_n$ on positive boxes makes their multiplicity independent of shape.
5. **Scope.** A vanished residue never proves that a coefficient
   vanishes identically. The revised statement separates the slope bound
   at $p\ge5$ from the small primes and distinguishes polynomial evaluation
   from exact detection of zero roots. For the one-root result in the
   third side, $X,Y$ stay fixed. For the iteration result the entire
   primitive box stays fixed.

## Computational audit

The [calculator](../verification/related/rectangular_box_levels.py) uses
the constant cases when the harmonic test decides them. To exercise the
rest of the implementation the checker also calls the polynomial routines
directly. The following checks passed. Some ranges overlap.

| Check | Coverage |
| --- | --- |
| Prime factors in (6) | 47 weights at primes 5 through 101 |
| Primitive shapes | 75,984 classes $(1,y,z)$ with $y,z$ running through every residue at those primes. Exactly 66 needed the second coefficient |
| Prior exact calculator | 14,196 levels on the [earlier grid](RectangularBoxValuationAudit.md#reproducible-checks), including 448 direct integer differences |
| Forced evaluation through the polynomial | 770 levels with sides at most 5 and grid primes at least 5. Only the shortcut was disabled |
| Series against independently computed cell moments | 216 comparisons to 18 digits, with six boxes, six primes and scales $1,2,p,p+1,p^2,p^4$ |
| Classical Wolstenholme primes | Unit cube at levels 1, 2 and 15 for 16,843 and 2,124,679 |
| Boundary cases | Empty boxes, invalid inputs, repeated, zero and nonsplit roots, and precision retries up to 64 digits |

### Testing nonconstant polynomials

No example of a higher-order prime was found. Two genuine box series
become nonconstant modulo $p$ after subtracting a fixed value and removing
their content. The table concerns **only** $G(T)-G((p+1)^2)$.

| Prime | Primitive box | Content order | Degree | Order at $T=1$ | Order at $T=p^2$ |
| ---: | --- | ---: | ---: | ---: | ---: |
| 7 | $(1,1,1)$ | 6 | 1 | 7 | 6 |
| 11 | $(1,1,18)$ | 8 | 2 | 9 | 8 |

In both cases the checker compares the factorization coefficient by
coefficient and verifies orders against the earlier logarithm routine.
A separate constructed example $11^8(T-11^4-11^9)^3$ forces four
precision rounds. These tests exercise cancellation and the code's
handling of insufficient digits. They provide no evidence that a
higher-order prime exists.
