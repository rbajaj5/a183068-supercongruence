# Audit of individual box coefficients

**Verdict · Audited draft, December 30, 2026.** The
[pointwise note](RectangularBoxFixedValues.md) gives a zero criterion
and valuation for the constant coefficient, excludes specific rational
squares as roots and gives a bounded algebraic test for any coefficient.
Two independent AI-assisted reviews checked the mathematical draft.
The exponent in the multiplication argument was corrected and reviewed
again. A separate pass checked Section 7, including the binary case.
Specialist review remains open.

**Scope and source status.** This is a structural follow-on to
[RECTBOX-E](RectangularBoxElementaryBarrier.md). The unrestricted
elementary-value question for a nontrivial fixed polynomial remains
open. Section 6 is conditional on a recent preprint. None of the
other results requires it. No higher-order prime is exhibited and
no priority claim is made.

Run these checks with Python 3.10 or later at the repository root.

```sh
python3 verification/related/verify_rectangular_box_fixed.py
python3 verification/related/verify_rectangular_box_gamma.py
```

## Prior work

The search covered journal archives, arXiv, Hexagon, GitHub and
general web results. Queries combined MacMahon plane partitions,
rectangular boxes, A183068, A352656, supercongruences, rational
dilations and prepared polynomial roots. Other searches covered
Volkenborn moments, multiple log-gamma functions, $p$-adic zeta
values, Morita gamma at rational points, Lang–Rohrlich relations,
bounded algebraic recognition and Hensel lifting. The closest
matches below explain the ingredients. I found no source settling
the full elementary-value question for this $W$. The search does
not rule out equivalent statements in other terminology.

- **Level series.** The [valuation proof](RectangularBoxValuations.md)
  and [level law](RectangularBoxLevelLaw.md) supply the harmonic test
  and the preparation. [Booker, Hathi, Mossinghoff and Trudgian,
  Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4) give the
  exhaustive prime range. The regression checker recomputed
  $H_2/p^2\bmod p$ as 13,520 and 500,305 at 16,843 and 2,124,679.
  The prime search itself was taken from the paper. McIntosh's
  conjecture, discussed there, would imply $W=1$ for all boxes by
  the [equivalence of Aebi and Cairns, Theorem 2](https://ems.press/content/serial-article-files/45540#page=2).
- **Special values.** [Imai (1993)](https://www.jstage.jst.go.jp/article/tmj1949/45/4/45_4_505/_article/-char/en)
  studies positive integral $L$-values and multiple log-gamma functions.
  [Kamano, Section 5](https://www.impan.pl/shop/publication/transaction/download/product/83623#page=11)
  gives the multiple log-gamma recurrence used in the
  [previous identification of the outer function](RectangularBoxElementaryAudit.md#identifying-the-outer-function).
  [Lai and Sprang, (2.4) and Lemma 2.10](https://arxiv.org/pdf/2306.10393#page=11)
  give the Volkenborn integral and distribution law used here.
  Their [irrationality result](https://arxiv.org/abs/2306.10393)
  concerns a family of odd values. It does not give an elementary
  expression or an impossibility result for a prepared coefficient.
- **Independence questions.** [Davidson's preprint](https://hexagonmath.org/2612.02000v1)
  proposes independence of odd $p$-adic zeta values assuming comparison
  results. Even taking the corresponding nonvanishing of $\zeta_p(3)$
  as an input would give $m=0$ and a nonzero $w_0$, leaving the unit
  $V(0)$ in $w_0=-3p^{4-\mu}\zeta_p(3)/V(0)$. Algebraic independence
  concerns finite polynomial relations. The series defining a root
  of $G$ is generally infinite.
- **Rational gamma values.** The [Gross–Koblitz formula](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/gross_koblitz.pdf)
  in the [normalization of Barman, Rahman and Saikia, Theorem 2.4](https://arxiv.org/pdf/1511.09192#page=4)
  supplies complete orbit products. The reflection, multiplication
  and orbit generators used in Section 5 are the generators in
  [Baker's Theorem 1.1(6)](https://hexagonmath.org/pdf/2612.11489v1#page=2).
  Equations (6)–(8) show how a particular real absolute value prevents
  a zero when the vector lies in their rational span. This direction
  is proved directly. The extra hypothesis in Section 6 is the reverse
  implication from algebraicity to membership in that span. Compare
  [Price's related preprint](https://hexagonmath.org/2612.10632v1)
  on the fractional-part matrix. These recent transcendence claims
  and their prerequisites have not been independently established in
  this audit.
- **Bounded recognition.** Reconstructing algebraic numbers from
  approximations is a classical problem. Compare
  [PARI/GP's algebraic dependence search](https://pari.math.u-bordeaux.fr/dochtml/html/Vectors__matrices__linear_algebra_and_sets.html#algdep),
  [Kronecker's factor method](https://users.encs.concordia.ca/~ford/UNCG/polfaci.pdf#page=1)
  and [Conrad, Hensel's lemma, Theorem 4.1](https://kconrad.math.uconn.edu/blurbs/gradnumthy/hensel.pdf#page=6).
  Section 7 uses an elementary resultant estimate and exhaustive
  enumeration so even a negative outcome has a specified scope.

## Independent mathematical audit

1. **Normalization.** Differencing $pqB(q)$ gives the correct
   rational derivative. With $r=2j+2$ the factor $1/r$ in the
   logarithm cancels the $r$ in the inverse moment and integrating
   contributes $1/(r+2)$. In particular $g_0=-3p^4\zeta_p(3)$.
   The order formula uses the first nonzero coefficient so no lower
   terms of $V$ enter. At other indices multiplication by $V$ mixes
   coefficients.
2. **Signed telescoping.** The four entries include the negative
   total. Reversing a step contributes one minus sign. When two
   entries are integral the product has strictly negative valuation
   at a prime of the remaining denominator, before possible inversion.
   At $p$ every factor is in $1+p^2\mathbb Z_p$. These two valuations
   serve different purposes.
3. **Gamma reduction.** Telescoping the Morita recurrence gives the
   exponent $pN-j$ in the product. The two remaining differences
   remove the affine ambiguity. Negative rational shifts still
   introduce only rational $p$-units. Three nonzero fractions of
   integral sum have total weight $\pm1/2$. A nontrivial Gauss sum
   over a field of size $q$ has squared modulus $q$ by character
   orthogonality, also under conjugation. In (8) one raises to an
   integer power before comparing the $p$-valuations of rational
   numbers.
4. **Correction after review.** Requiring only $2(p-1)\mid A$ and
   $Ac\in\mathbb Z$ was insufficient. At $p=7$, $b=18$, $k=2$,
   $s=1/9$ one has $\delta=3$, $c=1/3$. The old choice $A=12$
   gives $J(s)^{12}\equiv1\bmod7$ while $2^4\equiv2\bmod7$.
   The corrected exponent $2(p-1)\operatorname{den}(c)$ is 36 here.
   It kills the fourth root of unity and ensures that $Ac/(p-1)$ is
   an integer. Both reviewers confirmed the correction. The failing
   choice remains a negative control.
5. **Any index.** The Sylvester determinant bounds both the pairwise
   resultant and the derivative resultant. The adjugate gives
   integer Bézout coefficients. Scaling by $p^n$ makes the lifted
   equation linear modulo $p$ even when the original derivative
   vanishes there. The test uses only the input residue, and equality
   of numbers still requires an independent argument.
6. **At 2 and 3.** The [small-prime proof](RectangularBoxValuations.md#4-the-primes-2-and-3)
   uses $v_2(2)=1$ and a quotient in $1+4\mathbb Z_2$ with no sign
   ambiguity. At the first and all later lifts the normalized
   logarithm is $-4\bmod8$, since the next term is a multiple of
   eight and the tail is at least as deep. No parity assumption
   is needed. At 3 the leading term is $-81/4$ modulo $3^5$.
   The polynomial is 1 at both primes. Sections 2–6 apply only to
   $p\ge5$. Section 7 also works at 2 and 3.

## Exact checks

The [fixed-box checker](../verification/related/verify_rectangular_box_fixed.py)
and [gamma checker](../verification/related/verify_rectangular_box_gamma.py)
passed. The six earlier rectangular box checkers also passed.

| Check | Range | Passed |
| --- | --- | ---: |
| Inverse unit moments versus the level series | $p=5,7,11,13,17,19$, even $r$ from 2 to 12, four boxes, $N=3$ | 144 |
| Signed products versus the exponential of (4) | Same primes, primitive sorted sides through 5, reduced $t=\pm1/b,\pm2/b$ with $b\le5$ prime to $p$, at least two integral entries, modulo $p^{12}$ | 1,588 |
| One integral entry with complete orbits | Same primes, reduced triples through denominator 13, both signs and two placements of the integral entry | 376 |
| Gamma multiplication | $(p,n)=(5,8),(7,7),(11,6)$ modulo $p^n$, all rows at denominators 3 through 21 prime to $p$ | 354 |
| Gamma first difference after two further differences | Same precisions, eight boxes, denominators 3 through 11 prime to $p$, numerators $1,-2,3,-4$ | 205 |
| Span test versus the fractional-part matrix | Six primes from 5 through 19, primitive unordered nonzero residue triples of sum zero modulo $b$, $3\le b\le30$, $p\nmid b$ | 6,992 |
| Bounded algebraic test versus digit-by-digit lifting | Every residue at (9) for $p=2,3,5,7$, $L=2$, $H=1,2$ | 5,098 |

For the inverse moment $Z_N=p^{-N}\sum_{1\le u\lt p^N,\,p\nmid u}u^{-r}$,
the checker uses $Z_N$ modulo $p^N$ by computing the raw sum modulo
$p^{2N}$. Indeed expand $(u+ap^N)^{-r}$ and average over $0\le a\lt p$.
After division by $p^N$ the linear term sums to zero modulo $p^N$ by
pairing $u$ with $p^N-u$ since $r+1$ is odd. The quadratic average
is integral for $p\ge5$. Degrees $k\ge3$ contribute order at least
$(k-1)N-1\ge N$. Hence $Z_{N+1}-Z_N\in p^N\mathbb Z_p$ and the same
error bound holds for the limit. The coefficient precision used is
$N+r+2-v_p(r(r+2))$.

The [dilation test](../verification/related/rectangular_box_fixed.py)
gave 234 complete orbit exclusions and 260 more by linear algebra.
The other 6,498 matrix comparisons were inconclusive about roots.
Agreement with the matrix on this grid does not establish the
transcendence claim. The program skips the harmonic shortcut to
demonstrate the scope of this particular test.

The [bounded algebraic search](../verification/related/rectangular_box_algebraic.py)
found candidates in 80 of the 5,098 residue classes. At $p=2$ only
two of the four residue roots of $X^2+7$ modulo $2^{17}$ lift.
The program also excluded degree at most 2 and height at most 4
for all three lower coefficients of the **modified** series
$G(T)-G((p+1)^2)$ at $(p,\xi)=(7,(1,1,1)),(11,(1,1,18))$.
These controls exercise degrees one and two. The original polynomials
at those boxes are both 1. No positive-degree example for the
unmodified problem was used.
