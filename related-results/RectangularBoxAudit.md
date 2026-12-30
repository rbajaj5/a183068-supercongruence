# Audit of the rectangular box theorem

**Verdict · Audited draft, December 30, 2026.** The [proof](RectangularBoxFourthPower.md)
establishes the count congruence for every nonnegative integer box, every
prime $p$ and every level $r\ge1$. The quotient has the full precision
exactly when $p$ is odd or some side is even. The dyadic argument is
complete. Separate AI-assisted reviews rederived the argument and tested
the boundaries. No proof-level defect was found. Specialist review remains
open.

**Prior work.** The count theorem has earlier proofs. The point of this
version is to calculate the quotient in one finite congruence, including
the exact loss for three odd sides at 2. No priority claim is made.

Run `python3 verification/related/verify_rectangular_fourth_power.py` from
the repository root. The [checker](../verification/related/verify_rectangular_fourth_power.py)
uses only the Python 3.10+ standard library.

## What was already known

- **Statement.** Peter Bala's [A352656](https://oeis.org/A352656) counts
  $n\times n\times2n$ boxes. Its [Conjecture 1](https://github.com/oeis/oeisdata/blob/main/seq/A352/A352656.seq#L6-L9)
  ranges over three independent nonnegative sides. The entry prints
  $p^{4k}$ with $r$ as the only level parameter. We read $k=r$, as do the
  proofs below. The specialization to $n,n,2n$ is Conjecture 3.
- **General written proof.** [Andrew R. Epstein's manuscript](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L1-L44)
  is present in a [commit dated August 1, 2026](https://github.com/Eppie/oeis-proofs/commit/8972c7002b602397bf6840265b153d7c07c62250).
  That date identifies a revision, without settling public priority.
  [Section 1](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L103-L129) gives the unit factorization
  and valuation transport. [Sections 6 and 7](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L402-L479)
  prove the all-prime result, including the compensation by the smaller
  count for three odd sides. For $p\ge5$ the manuscript gives the stronger
  quotient bound $4r+v_p(abc(a+b+c))$. For three odd sides at 2, Section 7
  gives $v_2(U_r-1)\ge4r-2$. The calculation here gives equality for
  every such box and level.
- **General Lean proof.** Open Math Agents merged
  [@romechenko's proof](https://github.com/lefttosolve2/open-math-agents/pull/17823)
  on November 29, 2026, followed by [@hafidh561's revision](https://github.com/lefttosolve2/open-math-agents/pull/161758)
  on December 16. The [first solution](https://github.com/lefttosolve2/open-math-agents/blob/496c99a567a9250656f75d8fd784037d4bd0462c/proofs/oeis-a352656.lean#L1714-L1731)
  quantifies over arbitrary sides and includes the prime 2. Its
  [opening comments](https://github.com/lefttosolve2/open-math-agents/blob/496c99a567a9250656f75d8fd784037d4bd0462c/proofs/oeis-a352656.lean#L3-L18) credit the square-base
  result of Bajaj and Burns and the cube argument of @physbuzz. It pairs
  factors after squaring. Here each translated square pairs its own
  diagonals directly. We inspected the statements and relevant proofs
  in source form. We did not rebuild the Lean projects.
- **Scope of other results.** The [square-base proof](SymmetricBoxPlanePartitionTower.md)
  treats $N,N,cN$. [Enze Long's Theorem 2](https://github.com/lavidal/SolvedConjectures/blob/7a917ae17909588cffc5ceb531eeb1c167527ce0/papers/macmahon-a008793/paper.tex#L41-L59)
  gives the extra power of 3 for cubes. The [rectangular proof at 3](RectangularBoxesAt3.md)
  computes an exact exponent beyond the precision of (1). Its additional
  argument is separate from this audit.

The search covered OEIS, GitHub files and commit history, [Left to Solve](https://lefttosolve.com/p/oeis-a352656),
arXiv full text and general web results. Searches combined A352656, A352657
and A008793 with Bala, MacMahon, plane partitions, lozenge tilings, prime
powers, supercongruences, dyadic valuations and the expression $4r-2$.
Neither of the two general proofs above was found to state the all-odd
equality in this form. It may follow from their intermediate results or
appear under other terminology. The source comparison covers the stated claims. A full audit of the other
authors' arguments lies outside its scope.

## Independent checks of the proof

Use $q=p^r$, $D=abc(a+b+c)$ and $U_r=P_r/P_{r-1}^{\,p}$ as in the proof.

1. **Exact cancellation.** Counting the solutions of $i+j-1=s$ gives
   $\min(A,s)-\max(1,s+1-B)+1$ on the support. Replacing $(A,B,s)$ by
   $(pA,pB,ps)$ multiplies this number by $p$. On these diagonals
   $(ps+qc)/(ps)=(s+(q/p)c)/s$. This accounts for the entire previous
   power before any modular division. Each surviving numerator and
   denominator is a unit. It follows that $v_p(P_r)=p^r v_p(P_0)$.
2. **Translated squares.** For an offset $d=u+v$ introduce
   $f(z)=(qz+t)(q(z+2)-t)=t(2q-t)+q^2z(z+2)$.
   The paired product with multiplicity is $(f(d+c)/f(d))^t$.
   Subtraction gives $f(d+c)-f(d)=q^2c(2d+2+c)$. In the binomial
   expansion, terms of degree at least two in the correction vanish
   modulo $q^4$, even when $p=2$. In the linear term,
   $t/f(d)\equiv1/(2q-t)\pmod{q^2}$ because $p\nmid t$.
   The mean value of $2u+2v+2+c$ over the squares is $a+b+c$.
   Multiplying by the number of squares and by $c$ gives $D$.
3. **Reciprocal sum.** With $s=q+t$, reflection replaces $t$ by
   $q-t$. Add the two sums before dividing by anything. This gives
   $2W=3qK$, with $K\equiv-\sum t^{-2}\equiv-\sum t^2\pmod q$
   over units. If $S(n)=(n-1)n(2n-1)/6$, the positive square sum
   is $S(q)-p^2S(q/p)=q(p-1)(2q^2/p-1)/6$. For $p=2,3$ the last
   parenthesis is a unit and $v_p(6)=1$, so the residue determines
   $v_p(K)=r-1$ exactly. Taking valuations in the rational identity
   gives $2r-2$ for $W$ at 2 and $2r$ at 3. For $p\ge5$ it gives
   at least $2r$.
4. **Dyadic boundary.** With $v_2(2)=1$, the single term at $q=2$
   gives $W=1/3$ and $2W=6/9$. Thus $U_1\equiv1+4D/3\pmod{16}$.
   If a side is even, $4\mid D$. Otherwise $D$ is odd, so the correction
   has valuation $4r-2$ and cannot cancel against the error modulo
   $2^{4r}$. In both cases $U_r\equiv+1\pmod4$. In the all-odd case,
   complementation pairs volumes $k$ and $abc-k$, which are distinct.
   Hence $v_2(P_0)\ge1$, and the preceding square supplies
   $2^r v_2(P_0)\ge2$ powers. For the first doubling of the unit cube
   the difference is exactly 16. Empty boxes have constant count 1.

The revised exposition specifies all removed diagonals, records the fixed
point at $q=2$ and states the exact count valuation separately. These
clarifications leave the theorem unchanged.

## Reproducible checks

| Method | Range | Passed |
| --- | --- | ---: |
| Count chains of weakly decreasing rows and compare with the integer binomial product | All ordered triples with sides 0 through 5 | 216 |
| Multiply individual surviving cells of one square and compare with the predicted residue | $q=2,4,8,16,3,9,27,5,7,11$, $d=0,1,2,5,17,10^{12}+1$, $c=1,2,3,5$ | 240 |
| Compute hyperfactorial valuations and units independently of the diagonal decomposition | $1\le a\le b\le c\le12$, all 39 prime and level pairs below | 14,196 |
| Compare both full integers' valuations and unit residues with those tables | Same sorted triples with $c\le6$, $p=2,3,5,7$ and $r=1,2$ | 448 |

The maximum levels are 10 for 2, 7 for 3, 4 for 5, 3 for 7 and 11,
and 2 for 13, 17, 19, 23, 29 and 31. Each range starts at 1. The final
row is a subset of the preceding row. The 56 all-odd triples at each of
ten dyadic levels account for all 560 quotient exceptions. All count
congruences passed. The checker also measures the exact valuation of the
difference on the 20 all-odd dyadic full-integer cases and checks the
failure of composite dilation by 6. These finite checks supplement the proof.
