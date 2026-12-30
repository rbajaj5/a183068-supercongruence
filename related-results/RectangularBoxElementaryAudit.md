# Audit of the elementary formula criterion

**Verdict · Audited draft, December 30, 2026.** Two independent
AI-assisted reviews of the [proof](RectangularBoxElementaryBarrier.md)
found no blocking gap. The criterion concerns the entire tuple as a
function of three primitive sides on each ball with fixed content and
degree. The obstruction applies whenever there is a nonzero root,
including a repeated one. It also identifies the individual coefficient
when $d=m+1$. The result has not had specialist peer review.

**Source status · Structural follow-on to RECTBOX-C.** The new step
relative to the [rational obstruction](RectangularBoxRationalObstruction.md)
is to use the differential properties of a single function evaluated
at seven linear forms. This removes the degree-one and harmonic
hypotheses from the local criterion and permits a larger class of
formulas. Whether any actual prime requires the negative case is open.
No priority claim is made.

Run the [algebra checks](../verification/related/verify_rectangular_box_elementary.py)
and the relevant regression checks from the repository root with
Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_elementary.py
python3 verification/related/verify_rectangular_box_coefficients.py
python3 verification/related/verify_rectangular_box_levels.py
python3 verification/related/verify_rectangular_box_valuations.py
python3 verification/related/verify_rectangular_fourth_power.py
python3 verification/related/verify_rectangular_boxes_at_3.py
```

## Prior work and attribution

The search covered arXiv, journal sources, GitHub and general web
results. Search terms combined MacMahon, rectangular plane partitions,
A183068, Weierstrass preparation, polynomial coefficients and
Wolstenholme primes. Separate searches covered additive shifts,
differential transcendence, multiple $p$-adic log-gamma functions,
Abelian functional equations and planar webs. The earlier
[coefficient audit](RectangularBoxCoefficientAudit.md#prior-work)
records the combinatorial and preparation background. I found no
source giving this criterion for the box polynomial. Related work may
use different terminology or appear outside the indexed sources.

- **Additive shifts.** [Dreyfus and Hardouin, Lemma C.11](https://arxiv.org/pdf/1902.10558#page=39)
  gives the algebraic dependence criterion used in Section 3 with
  base $\mathbb C_p(q)$ and shift $q\mapsto q+1$. Compare
  [Hardouin and Singer, Proposition 3.1](https://arxiv.org/pdf/0801.1493#page=8)
  in a differential setting with additional field hypotheses.
  Section 3 proves the needed implication directly. Its pole test
  uses the necessity part of the discrete residue criterion of Chen
  and Singer, reviewed by [Arreche and Sitaula](https://arxiv.org/pdf/2402.07328#page=1).
  These general methods are established.
- **Special functions.** [Adamus, Theorem 2](https://arxiv.org/pdf/2109.11448#page=2)
  treats differential transcendence of Morita's $p$-adic gamma function.
  [Kamano, Section 5, (5.1) and (5.2)](https://www.impan.pl/shop/publication/transaction/download/product/83623#page=11)
  gives the relevant higher log-gamma recurrence. The calculation
  below identifies its connection with $f$. The proof works directly
  from the series and needs no transfer of transcendence from gamma
  to its logarithm or to special values.
- **Sums of composed functions.** [Pirio, Theorem A](https://arxiv.org/pdf/math/0212146#page=3)
  derives differential equations in the real setting with rational
  inner functions. [Dufour and Lehmann, Lemma 2-1](https://arxiv.org/pdf/1703.03725#page=4)
  gives the chain rule structure for holomorphic webs. The proof here
  checks the independence of the seven directions on the implicit
  surface, then uses the degree-six system over a field of $p$-adic
  germs. It does not assume that the unknown root is rational.
- **Higher-order cancellation.** For $p\ge7$ the condition $p^3\mid H_2$
  is equivalent to $\binom{2p-1}{p-1}\equiv1\bmod p^5$ by
  [Aebi and Cairns, Theorem 2](https://ems.press/content/serial-article-files/45540#page=2).
  [Booker, Hathi, Mossinghoff and Trudgian, p. 4](https://arxiv.org/pdf/2101.11157#page=4)
  discuss McIntosh's conjecture that this never happens. Their
  Theorem 1.1 and the [harmonic test](RectangularBoxValuations.md#5-a-harmonic-test-for-all-larger-primes)
  leave only 16,843 and 2,124,679 below $10^{11}$ to check for the
  stronger condition. The valuation checker recomputed
  $H_2/p^2\bmod p$ as 13,520 and 500,305 respectively. Thus $W=1$
  for every prime below that bound. The published exhaustive search
  was used as input.

### Identifying the outer function

Write $L_r$ for Kamano's $\operatorname{Log}\Gamma_{M,r}$ on
$\mathbb Z_p$. Its forward difference is $L_{r-1}$ for $r\ge1$,
and $L_0$ equals the $p$-adic logarithm on units and zero elsewhere.
For the centered step-one second difference $\delta^2$ in $q$, twice
telescoping the recurrence gives

```math
\begin{aligned}
\delta^2\big[L_2(1+pq)\big]
 &=\sum_{i,j=0}^{p-1} L_0(1+pq-p+i+j)\\
 &=\sum_{i=1}^{p-1}(p-i)\big(2\log_p i+\log_p(1-p^2q^2/i^2)\big)\\
 &=C+\delta^2 f(q),\qquad C=2\sum_{i=1}^{p-1}(p-i)\log_p i.
\end{aligned}
```

Indeed each of the arguments $pq\pm i$ occurs $p-i$ times and the
central term vanishes. Subtracting $Cq^2/2$ from $L_2(1+pq)-f(q)$
therefore leaves an affine function, first on nonnegative integers
and then on $\mathbb Z_p$ by continuity. This explains why a gamma
function appears in a question about boxes. Section 3 is a
self-contained alternative proof of the differential property needed
here.

## Independent proof checks

1. **Series and translation.** The binomial basis denominator also
   controls the quadratic part of $f$. Translation preserves the
   restricted series ring for shifts of norm at most one. Clearing
   denominators before using uniqueness avoids shifting a relation
   that is only known on a small open set. The Taylor sign in (2)
   is negative at degree $2k-1$, agreeing with $2kc_k$.
2. **Shift and poles.** The leading monomial argument uses fixed
   derivative order and total degree before lexicographic comparison.
   The gradient of the top homogeneous part supplies a constant
   vector different from zero. The paired orbit sum is $p$, nonzero
   in characteristic zero although zero in the residue field. The
   largest derivative order prevents cancellation.
3. **Root selection.** One tuple works densely on a smaller ball by
   taking closures in the $\mathbb Q_p$ topology. Polynomial division
   and the discriminant are used over a field before choosing a
   regular point of agreement. The squarefree part prevents a false
   use of the implicit function theorem at a repeated root. The
   argument needs continuity of the proposed branch and identity
   (1) at the points of agreement. It never chooses a continuous
   ordering of all the roots.
4. **Directions and derivatives.** Fixing $x$ gives a rank-two slice
   by the two coordinate ratios. An identically zero minor forces a
   fixed direction in each tangent plane, hence a short line by
   analytic differentiation. For the second direction, the two
   sides of (3) have $q^{-3}$ coefficients
   $4B+2A(a^2+b^2)$ and $B+A/2$. The difference reduces to $-1/2$.
   The determinant only needs to be a nonzero germ. Adjoining the
   derivatives through order five then suffices to close the field
   under differentiation. A polynomial relation over the constants
   transfers through a nonconstant argument on an open disc.
5. **Cancellation and boundaries.** The coefficients $A_4=12$,
   $A_6=30M$ make $g_1$ exactly proportional to $M$. When $g_0=0$
   a unit value of $M$ gives the elementary answer $T$. Lifting a
   zero of the completed square forces a different ball with
   $d\ge2$. This second case requires the uniform content bound and
   does not infer vanishing from a finite congruence.
6. **Small primes.** With $v_2(2)=1$ the paired quotient belongs to
   $1+4\mathbb Z_2$, so the logarithm preserves the order of the
   difference from one with no sign choice. At the first lift and
   all later lifts the normalized logarithm is $-4\bmod8$. Its
   second term is $-8(M-1)$ and later terms vanish modulo 8.
   This gives $\mu=2,W=1$ with no parity restriction. At 3 the
   leading term is $-81/4$ and the rest vanish modulo $3^5$, so
   $\mu=4,W=1$. See the [small-prime proof](RectangularBoxValuations.md#4-the-primes-2-and-3).
   The line argument is used only for $p\ge5$.

The reviews prompted an explicit corollary for $d=m+1$, a clarification
that analytic branches are fixed before selection, and a reminder
about polynomial extension at a vanishing denominator. The question
of numerical elementary values at a single integer triple remains open
in the nontrivial case. Nothing here excludes every possible finite
description by discrete operations.

## Reproduction results

All six commands above passed. The new checker uses integers and
rational numbers. Its prime range is the 24 primes from 5 through 101.

| Calculation | Range | Passed |
| --- | --- | ---: |
| Common kernel directions | All unordered pairs of forms | 18 of the first type and 3 of the second |
| Recurrence versus homogeneous expansion | $1\le k\le12$, each side from 1 through 3, $t=1,2,5$ | 972 |
| Determinant versus product of brackets | $(x,y,z)=(1,2,3)$, $t=1$, both partials from $-6$ through 6 | 120 nonsingular and 49 singular |
| Principal parts | Every pole orbit and derivatives 0 through 6 | 7,924 |
| Coefficient at infinity | All pairs of residues $a,b$ at every tested prime | 75,984 |
| Lifts with $z=1$ | One primitive zero modulo $p^p$ at each prime | 24 |

The new checker also compares the odd Taylor coefficients through
degree 11. The regression tests cover the previous finite formulas,
including 248 determinant comparisons and 14,196 level evaluations,
plus separate binary and ternary checks. The earlier artificially
centered examples exercise polynomial preparation only. The finite
checks test the algebra. The impossibility result rests on the proof.
