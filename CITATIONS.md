# Citations and later proofs

[Home](README.md) · [Claim index](RESULT_INDEX.md) · [Notes by topic](related-results/README.md) · [Collatz example](COLLATZ.md)

These are selected references to the summer 2026 notes. The links point
to the passages where other authors describe what they used or checked.
The local proof status and the later authors’ claims are separate.
We have not independently audited their proofs or rebuilt their Lean projects.

## Eñe products and shtukas

The [comparison](system/README.md) uses the following sources for distinct statements. The [claim index](RESULT_INDEX.md#eñe-products-and-shtukas) records the scope of the new deductions.

| Source | What we use |
| --- | --- |
| Ricardo Pérez-Marco, [*The eñe product over a commutative ring*](https://arxiv.org/abs/1911.09140), `4 and 7 | The determinant sign, multiplicative ghosts and tensor product identity. The earlier [collision note](related-results/JacobianCollisionEulerOrbitBridge.md) takes the reciprocal series. |
| Antoine-Auguste Le Blanc, [*Framed shtukas over Spec Z and the Riemann hypothesis*, v1](https://hexagonmath.org/pdf/2612.03103v1), Definition 1.2, Theorems 1.3, 1.4 and 2.5 | The marked graph, its displacement, generic lengths and the factor table. [The algebraic calculation](system/ENE.md) rederives the table independently of the proposed global argument. |
| Siyan Daniel Li-Huerta, [*How shtukas were invented*](https://math.mit.edu/~sdlh/notes/shtukas_intro.pdf#page=7), slide 7 | The left shtuka diagram. The [fiber calculation](system/GEOMETRY.md#tensor-products-on-a-fiber) fixes the ground field and composes the twists before taking a determinant. |
| ULAM.AI, [*Shtukas over Spec Z*](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf), `5, 8 and 10 | Arithmetic objects, replacement of reductions and the dimension test. The [source audit](https://github.com/rbajaj5/shtukas-existence-audit/tree/6d22b4eb4d0f47f9d21f501ab7d493631a83bf7a) distinguishes export replay, source compilation and mathematical interpretation. |
| [Langlands and local information](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/PROOF.md) | The conditional matrix law and the specified local factor. [The comparison note](https://github.com/rbajaj5/shtukas-existence-audit/blob/6d22b4eb4d0f47f9d21f501ab7d493631a83bf7a/COMPARISON.md) gives the entropy, carry and descent controls. |

The [original Gram branch snapshot](https://github.com/rbajaj5/a183068-supercongruence/tree/a59fc418cbdad72211d2d15a5655397be96afbe0/experiments/gaussian-prime-gram-zooms) supplies the [local calculation](experiments/gaussian-prime-gram-zooms/LOCAL.md), [framed factors](experiments/gaussian-prime-gram-zooms/ENE.md), [harmonic lags](experiments/gaussian-prime-gram-zooms/LAGS.md) and associated data. The [arithmetic snapshot](https://github.com/rbajaj5/a183068-supercongruence/tree/dbccc31ccb2fe5aaffd36a2dc3643e4d34b90f87) supplies the earlier proofs. Existing attributions refer to those works. The comparison chapters are AI-assisted drafts for review.

## A331562 and rational Collatz cycles

In [the August note](related-results/A331562UniformRationalDiagonal.md#theorem-1-uniform-determinant-ratio),
a matrix records which letter may follow the last one. A determinant
ratio counts words with prescribed letter multiplicities. Two uses of the
same calculation are worth distinguishing.

- **The original conjecture.** [Open Math Agents](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L22-L41) credits the ratio and develops the additional arithmetic for the [cubic congruence in every row](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L6645-L6672) for primes $p\ge5$.
- **An application by this project.** [Plasma AI pull request #61](https://github.com/plasma-ai/collatz/pull/61) uses residues as states to count extra cancellation in a finite family of rational cycles. The [worked example](COLLATZ.md) separates this calculation from the asymptotic argument.

## A352656 and arbitrary rectangular boxes

[Open Math Agents' proof](https://github.com/lefttosolve2/open-math-agents/blob/496c99a567a9250656f75d8fd784037d4bd0462c/proofs/oeis-a352656.lean#L3-L18)
credits the [square-base argument](related-results/SymmetricBoxPlanePartitionTower.md)
of Bajaj and Burns and describes how it uses @physbuzz's cube proof.
[Andrew R. Epstein's manuscript](https://github.com/Eppie/oeis-proofs/blob/8972c7002b602397bf6840265b153d7c07c62250/proofs/A352656-A352657.md#L31-L44)
also proves the general congruence. The [rectangular box note](related-results/RectangularBoxFourthPower.md)
uses translated squares to compute the quotient, including its exact loss
at 2 for three odd sides. The [audit](related-results/RectangularBoxAudit.md)
compares these statements with Bala's Conjecture 1.

## A008793 and the extra power of 3

Enze Long [cites the July 30 proof](https://github.com/lavidal/SolvedConjectures/blob/7a917ae17909588cffc5ceb531eeb1c167527ce0/papers/macmahon-a008793/paper.tex#L34-L45)
of [Bala's cube congruence](https://github.com/rbajaj5/a183068-supercongruence/pull/78)
and [formalizes the stronger modulus $3^{4r+1}$](https://github.com/lavidal/SolvedConjectures/blob/7a917ae17909588cffc5ceb531eeb1c167527ce0/SolvedConjectures/MacMahonA008793.lean#L2017-L2033).
The [corollary for cubes at 3](related-results/SymmetricBoxPlanePartitionTower.md#corollary-for-cubes-at-3)
derives this refinement from the August 1 argument and gives the exact valuation.
The [rectangular box proof draft](related-results/RectangularBoxesAt3.md)
extends the congruence at 3 to arbitrary side lengths and distinguishes
the valuation of the difference from that of the quotient minus one.

## Adjacent Apéry numbers

Peter Bala [listed twelve congruences](https://oeis.org/A357956/a357956.pdf).
Our [July reduction](related-results/AperyRankOneDefectPacket.md) identifies
three linear relations among four adjacent differences. Laurits Nitter
Rognerud’s [chronology](https://github.com/laurits-rognerud/bala-apery-supercongruences/blob/25b6fa3252cbb51987b5e927a1e2f8856fc8ed18/README.md#L7-L26)
identifies the same vector after a change of order and scale. He credits
the reduction, gives an independent proof and records earlier proofs,
including Roberto Blanco Gómez’s work and the separate results at five.
See the [two parts of Rognerud’s argument](related-results/AperyRankOneDefectPacket.md#7-later-work).

## Odd Apéry moments

[Quinn Savitt’s discussion of prior work](https://github.com/QuinnSavitt/bala-oeis-conjectures/blob/ec2431e39909403553d862e3912dbddbd4f1201f/papers/a357512/a357512.tex#L102-L110)
credits our [moment calculation](related-results/AperyOddMomentPrimeClassification.md)
for A357510, the case $m=2$ of A357512 for every $n$ coprime to six,
the prime-index criterion for every $m$, and a counterexample at $m=9$.
Savitt’s [summary of the extension](https://github.com/QuinnSavitt/bala-oeis-conjectures/blob/ec2431e39909403553d862e3912dbddbd4f1201f/README.md#L134-L140)
explains the passage to composite indices for general $m$ and the
minimality result for $m\le100$.

## A365029

The [prime boundary](related-results/BalaOeisSupercongruenceQueue.md#2-a-stronger-boundary-theorem-for-a365029),
[first two levels](related-results/A365029FirstTwoLevels.md) and
[reduction for higher levels](related-results/A365029AllLevelDigitReduction.md)
are credited in [Sarvesh Kapre’s Lean source](https://github.com/lefttosolve2/open-math-agents/blob/d5a7c4d1b791f882e8c950b2ceaf6cfe21fadded/proofs/oeis-a365029.lean#L4-L9).
The [full theorem](https://github.com/lefttosolve2/open-math-agents/blob/d5a7c4d1b791f882e8c950b2ceaf6cfe21fadded/proofs/oeis-a365029.lean#L1253-L1263)
allows $A\ge2$, $B\ge0$ and $p\ge5$. [Taylor Bereiter](https://github.com/taylorbereiter/sequence-proof-notes/blob/5c58962fd707c2cfffa6219b2ec49ccc52b43477/congruences/a365029-full.md#L3-L17)
gives an independent argument for $B\ge1$, including A365029 at $(2,1)$.

## A060941

Our [checker](https://github.com/rbajaj5/a183068-supercongruence/blob/4a1f7969174cd1aa2800082cda38b35da81f4723/verification/related/verify_exponential_coefficient_cartier.py#L166-L180)
listed two values while the [note](related-results/ExponentialCoefficientCartierReduction.md#3-a060941)
left the recursion undecided. [Taylor Bereiter](https://github.com/taylorbereiter/sequence-proof-notes/blob/5c58962fd707c2cfffa6219b2ec49ccc52b43477/congruences/duchon-counterexample.md#L13-L25)
recomputed the values and recognized the contradiction. At the first
iteration the values at 1 and 7 are respectively 2 and 4 modulo 7.
The proposed recursive congruence already fails modulo 7. Bereiter also
discusses the separate result on direct powers of the generating function.

## A376466

The [companion note](related-results/A376AperyCompanionReduction.md) gives a
counterexample for shifted indices. For ordinary indices, the
[two-moment argument](related-results/A376466OrdinaryTower.md) leaves a
specific cancellation to prove. [blakestone-x](https://github.com/blakestone-x/math/blob/f36fd2289894a5105747c7986bdf70aa3a91e92b/OEIS/A376466-ordinary-cubic-tower/README.md#L14-L27)
credits both notes and gives a generating-series argument.
[Taylor Bereiter](https://github.com/taylorbereiter/sequence-proof-notes/blob/5c58962fd707c2cfffa6219b2ec49ccc52b43477/congruences/a376466-ordinary.md#L3-L11)
credits the signed convolution and gives an independent proof by summation
by parts for $p\ge5$.

## Citing this collection

For a specific result, cite the question’s original source, the relevant
note and theorem number, and the commit you read. If the note gives a
reduction, please credit the later proof separately.
