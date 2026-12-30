# Audit of the rectangular box valuations

**Verdict · Audited draft, December 30, 2026.** For every prime and every
positive level, the [valuation theorem](RectangularBoxValuations.md)
determines the order of the count, the quotient minus one and the
difference of counts. The dyadic case is complete. The general answer
combines a short formula with a finite calculation in case the harmonic
test vanishes to higher order. No proof-level defect was found in the
independent AI-assisted reviews of the argument and code. Specialist
review remains open.

The [source comparison below](#prior-work) distinguishes the known
congruence from the exact orders. There is no priority claim. Run the
[checker](../verification/related/verify_rectangular_box_valuations.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_valuations.py
```

## Prior work

- Peter Bala formulated the all-prime congruence in [A352656, Conjecture 1](https://oeis.org/A352656).
  The [previous audit](RectangularBoxAudit.md) identifies prior proofs,
  including the [Open Math Agents Lean solution](https://github.com/lefttosolve2/open-math-agents/blob/496c99a567a9250656f75d8fd784037d4bd0462c/proofs/oeis-a352656.lean#L1714-L1731).
  That congruence alone gives a lower bound on the difference.
- [Friedland and Krattenthaler, Lemma 6.1](https://arxiv.org/abs/math/0508498)
  give dyadic scaling of the counts in (6.4) and parity for three odd
  sides in part (4). Our [earlier proof](RectangularBoxFourthPower.md)
  gives the exact quotient loss for three odd sides. The present proof
  computes the order also for every choice of even sides.
- Andrew R. Epstein gives [the all-prime theorem and a shape-dependent
  lower bound for primes at least 5](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L31-L44),
  [valuation transport](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L103-L129)
  and [a logarithmic expansion](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L154-L204).
  His [Section 7](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L432-L479) treats 2, and
  [Section 9](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L501-L519) gives a Bernoulli leading term
  and discusses generic equality. We use the paired product to control
  the entire tail after removing the shape factor, including when that
  factor has large valuation. The literature on exceptional primes
  below supersedes the numerical aside in Section 9.
- The [exact proof at 3](RectangularBoxesAt3.md) already has the moment
  bound by falling factorials and the exact ternary valuation. Those
  arguments are reused here.
- [Booker, Hathi, Mossinghoff and Trudgian, Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4)
  identify 16,843 and 2,124,679 as the only Wolstenholme primes below
  $10^{11}$. [Keith Conrad, p. 5](https://kconrad.math.uconn.edu/blurbs/gradnumthy/padicharmonicsum.pdf#page=5)
  records the valuation 3 of the ordinary harmonic sum at both primes.
  [Santiago Pineda Montoya, p. 26](https://hexagonmath.org/pdf/2612.10767v1#page=26)
  gives the inverse-square residues used here in a study of binomial
  sums. Our code recomputes them and checks both cube differences
  independently. We did not repeat the prime census.

The search covered OEIS, GitHub source and history, arXiv full text,
Hexagon and general web results. Queries combined A352656, A352657 and
A008793 with MacMahon, boxed plane partitions, lozenge tilings,
supercongruences, exact valuations, factorial ratios, dyadic scaling,
Wolstenholme primes and higher harmonic sums. We found no prior statement
covering the full exact rule, the normalized two-term residue and its
terminating calculation together. Related formulas can have equivalent
forms. This search does not establish originality.

## Independent mathematical checks

1. **One dilation.** In the hyperfactorial formula the exponent of a
   factor $t$ in the product at size $pn$ is $\max(pn-t,0)$.
   At $t=pu$ this is $p\max(n-u,0)$. The extra powers of $p$ cancel
   because the alternating box sum of $\binom n2$ vanishes. This
   rederives valuation transport without diagonal multiplicities.
   In the diagonal proof each denominator $ph\pm t$ is a unit. Pairing
   contributes the same sign in numerator and denominator and leaves
   $U\equiv+1\bmod p^2$. The original product also proves $U>1$.
2. **Moment normalization.** Summing $(i+j+1)^{2k}$ twice equals a
   second finite difference of
   $G(n)=\sum_{t=1}^{n-1}(n-t)t^{2k}$, with $G(0)=0$. Hence $T_k$
   is the third difference with steps $X,Y,Z$ at zero. For the first
   two moments one may take $G(n)=(n^4-n^2)/12$ and
   $G(n)=n^6/30-n^4/12+n^2/20$, respectively. These give $L$ and
   $L(M-1)$, confirming both the sign and the constant in (3).
   For general $k$ the falling factorial division is polynomial
   before evaluation. Thus large powers in $L$ cannot consume precision
   beyond the stated denominator bound.
3. **Tail and stopping.** The bound $2k-v_p(k)-e_k\ge k-1$ holds
   before multiplying by $S_k$. It justifies the exact integer division
   in the calculator. If the residue at precision $m$ is nonzero it
   determines the order. The upper bound on the number of arrays and
   $\Delta>0$ force this to happen by $m=N$. A zero residue alone is
   never treated as an equality.
4. **Small primes.** At $p=2$ we use $v_2(2)=1$. The first logarithmic
   term after normalization is $-4$, the second is divisible by 8,
   and the tail starts in $8\mathbb Z_2$, even at $r=1$. The unit cube
   gives $v_2(U-1)=2$, $v_2(\Delta)=4$. At 3 the leading weight is
   $9/4$, which supplies two more powers than the explicit $3^2$.
   At 5 the weaker precision $5^5$ suffices. At 7 the first-term
   approximation is used only modulo $7^6$.
5. **Higher harmonic cancellation.** Reflection gives
   $H_1=-pH_2/2+p^3H_4/4\bmod p^6$ for $p\ge11$. The first two
   moments contribute coefficients $1/4$ and $-5(M-1)/4$ of $p^5H_4$.
   All other terms vanish modulo $p^8$. This checks the coefficient
   $(6-5M)/4$. If $p^3\mid H_2$, using the ordinary-prime equality
   would be unjustified. No actual prime in that branch was identified.
   Under the additional condition $v_p(H_4)=1$ the coefficient of $M$
   in $F/p^6\bmod p$ is a unit. The form $X^2+XY+Y^2$ represents every
   residue by completing the square and intersecting two sets of size
   $(p+1)/2$. This proves the conditional variation without presuming
   the existence of such a prime.

The audit clarified the scope of that final branch and corrected decimal
input and output in the [command-line calculator](../verification/related/rectangular_box_valuations.py)
for numbers exceeding Python's default string conversion limit. It left
the mathematical statements unchanged.

## Reproducible checks

All checks below passed. Rows overlap. All residues are computed exactly.

| Test | Range | Cases |
| --- | --- | ---: |
| Compare orders against separate hyperfactorial valuation and unit tables | $1\le a\le b\le c\le12$ at the 39 levels listed below | 14,196 |
| Reconstruct both integer counts by products of binomials and measure the difference | $c\le6$, $p=2,3,5,7$, $r=1,2$ | 448 |
| Compute the logarithm directly from the measured quotient to eight normalized digits and run the finite search | $c\le6$, all eleven grid primes, $r=1,2$ | 1,232 |
| Compare harmonic formulas for the same grid | Five digits at 5, six at 7, eight for $p\ge11$ | 1,008 |
| Compare moments with cell sums | All ordered sides 1 through 5 and $k=1,\ldots,10$ | 1,250 |
| Compare 24 normalized digits with logarithms from full counts | $(1,1,1),(2,3,7),(4,4,8)$ at the first five primes, $r=1$ | 15 |
| Force the finite branch by bypassing only the initial harmonic test | $(1,1,1),(1,3,4),(5,7,9)$, $p=5,7,11,13$, $r=1,2,3$ | 36 |
| Test high divisibility in a side, the sum, or all sides | $(1,1,t),(1,2,t-3),(t,t,t)$ with $t=p^{40}$ at the first five primes | 15 |

The [grid](../verification/related/verify_rectangular_fourth_power.py)
uses every level from 1 through 10 for 2, 7 for 3, 4 for 5, 3 for 7 and
11, and 2 for 13, 17, 19, 23, 29 and 31. The checker also covers empty
boxes, invalid inputs and a unit cube at $p=2,r=15000$. The forced
searches test the code path on ordinary primes. They do not establish
whether any higher-order exception exists.

For the following first lifts the checker streams factorial units through
$3p$ to compute the unit cube difference independently of the harmonic
test. It also runs the finite moment search on these two primes.

| $p$ | $H_2\bmod p^3$ | $H_2/p^2\bmod p$ | $(P(p,p,p)-2^p)/p^5\bmod p$ |
| ---: | ---: | ---: | ---: |
| 16,843 | 3,835,443,494,480 | 13,520 | 13,064 |
| 2,124,679 | 2,258,507,276,080,677,505 | 500,305 | 1,871,292 |

The nonzero entries in the last column give the exact order 5 for these
two differences. The proof gives the formula for all boxes and levels.
