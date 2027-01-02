# Supercongruences

This evolving collection began with the [proof of the A183068 supercongruence](PROOF.md)
by Ravi Bajaj ([@rbajaj5](https://github.com/rbajaj5)) and Alexander “Ben” Burns ([@fqlx](https://github.com/fqlx)).

**[Rational Collatz cycles](COLLATZ.md) · [A183068 proof](PROOF.md) · [Apéry numbers](#apéry-numbers) · [Later work](#later-work) · [Citations](CITATIONS.md)**

How much does a sequence change when you multiply its index by a prime?
For [A183068](https://oeis.org/A183068), doubling the index from 1 to 2
changes the value from 26 to 3,246. The difference is $3220=4\cdot805$.
The factor of four is the first case of a divisibility law that Peter
Bala proposed for every prime.

**From cubes to rectangular boxes.** Does [Enze Long’s extra power of 3 for cubes](CITATIONS.md#a008793-and-the-extra-power-of-3)
survive when all three sides differ? Our [proof draft](related-results/RectangularBoxesAt3.md)
gives the exact exponent for every rectangular box. For example, tripling
the sides of a 1 × 3 × 4 box raises the number of plane partitions from
35 to 217,233,856,319,480. The difference between the new count and
$35^3$ has exactly five factors of 3. [Check the calculation](verification/related/verify_rectangular_boxes_at_3.py).

**What if we mark four positions in each word?** At $n=23,k=1$ the summand
has four distinct ace labels and 44 other positions. The [marked proof](related-results/MarkedA183068.md)
shows why the substitution $(1+x)^p-1$ preserves the original modulus.
Using $x^3$ instead loses a coefficient worth $27\bmod 81$. The
[one-point ace example](related-results/AceIncentives.md) asks how a scoring
incentive changes after conditioning on a sweep.

## Start here

| Question | Where to begin |
| --- | --- |
| How does this connect to Plasma AI? | [Counting rational Collatz cycles](COLLATZ.md) shows why 24 of 3,024 classes cancel an extra factor of five. |
| How does the original proof work? | [The proof in one screen](PROOF.md#the-proof-in-one-screen) explains the split into two kinds of summands. |
| What happened to Bala’s Apéry conjectures? | [The July reduction](related-results/AperyRankOneDefectPacket.md) and [later proofs](#apéry-numbers) explain how three relations connect several conjectures. |
| Which boxes satisfy fourth-power divisibility at every step? | [Every rectangular box](related-results/RectangularBoxFourthPower.md). The quotient loses two powers of 2 when all three sides are odd. |
| Exactly how many factors of the prime divide the difference? | [The valuation theorem](related-results/RectangularBoxValuations.md) and [calculator](verification/related/rectangular_box_valuations.py) cover every rectangular box, prime and level. |
| Can one formula cover every iteration, even at a hypothetical higher-order prime? | [The level formula](related-results/RectangularBoxLevelLaw.md) uses one polynomial per prime and primitive box. [Evaluate several levels](verification/related/rectangular_box_levels.py). |
| Can one formula give the full coefficients in the sides? | The [elementary formula criterion](related-results/RectangularBoxElementaryBarrier.md) allows exactly the powers of $T$ on balls of fixed degree and content. |
| What can we prove about one coefficient at a fixed box? | [Fixed values](related-results/RectangularBoxFixedValues.md) gives the constant term’s order and [tests algebraic candidates](verification/related/rectangular_box_algebraic.py) within chosen bounds. |
| Can we test elementary expressions of arbitrary degree? | [The expression criterion](related-results/RectangularBoxElementaryValues.md) tests every branch through a chosen size. [What finite samples leave open](related-results/RectangularBoxPerturbation.md) explains the unresolved step. |
| Does the exact recurrence force unbounded expression size? | [The recurrence](related-results/RectangularBoxMacMahonRecurrence.md) fixes every digit and [restricts possible roots](related-results/RectangularBoxBoundedDenominators.md). Divergence for individual coefficients remains open. |
| How many integer boxes could admit a short expression? | The [full rational shift](related-results/RectangularBoxFullShift.md) leads to a [linear bound on exceptional pairs](related-results/RectangularBoxSparseExpressions.md) when the first side and size budget are fixed. |
| Can the linear bound be improved? | [Exceptional pairs](related-results/RectangularBoxExceptionalPairs.md) grow more slowly than every positive power of the height for a fixed size budget and one nonzero root, with the original expression rules. An individual box can still be exceptional. |
| How do we compute the polynomial’s coefficients? | [Finite formulas](related-results/RectangularBoxCoefficients.md) give the content and each requested digit from ordinary box counts. |
| Does the extra power of 3 hold for rectangular boxes? | [The rectangular box proof](related-results/RectangularBoxesAt3.md) gives the exact exponent and shows why a 1 × 3 × 4 box is sharp at every step. |
| Which ternary deletions preserve it for every cube size? | [A three-test classification](related-results/TernaryMasks.md) leaves the full cube and 350 three-block antichains. [Run both checks](verification/related/verify_ternary_masks.py). |
| What happens when we cut Menger holes? | [The first deletion](related-results/MengerTripling.md) breaks the congruence even modulo 3. A 1 × 3 × 247 box isolates the loss of just the fifth factor. |
| Can two regions agree to higher order? | [Comparing box counts](related-results/BoxTriplingComparisons.md) gives $6r+1$ and $8r+4$, an odd-prime generalization and a braid counterexample. |
| Where can I find a sequence or method? | [Browse by topic](related-results/README.md) or search the [result index](RESULT_INDEX.md) by OEIS number or claim ID. |

<details>
<summary>Proof, manuscript and review history</summary>

| Question | Document | Status |
| --- | --- | --- |
| See the response to Peter Bala's suggested proof routes | **[BALA_VERSION.md](BALA_VERSION.md)** | Preserved public bridge document |
| Review the compact manuscript | **[ArXiv review draft](paper/README.md)** ([PDF](output/pdf/supercongruence-portfolio.pdf)) | Working draft for external review; not submitted or peer reviewed |
| Check what was audited and corrected | [Audit log](AUDIT.md) | Exact-text audit record |

</details>

## Core theorem

Peter Bala’s factorial sum for Paul D. Hanna’s sequence is

```math
a(n)=\sum_{k=0}^{n}\frac{(2n+2k)!}{k!^4(n-k)!^2}.
```

The proposed supercongruence is

```math
a(np^r)\equiv a(np^{r-1})\pmod{p^{2r}}.
```

The [proof draft](PROOF.md) covers every prime $p$ and all positive
integers $n,r$. The argument splits the
sum according to whether $p$ divides $k$. Carries account for the terms
that vanish. Multinomial scaling connects the others to the preceding
level. The case $p=2,r=1$ needs a separate parity argument.

## Apéry numbers

The [July 2026 note](related-results/AperyRankOneDefectPacket.md) reduced
several of Bala’s questions to three relations between changes in adjacent
Apéry numbers. It left those relations and a boundary case at five to be
proved.

[Laurits Nitter Rognerud](https://github.com/laurits-rognerud/bala-apery-supercongruences/blob/25b6fa3252cbb51987b5e927a1e2f8856fc8ed18/README.md#L7-L26) credits the July reduction
in his independent proof draft. His [follow-up in issue #124](https://github.com/rbajaj5/a183068-supercongruence/issues/124#issuecomment-7257112035)
explains how earlier work by Roberto Blanco Gómez and others covers
all twelve congruences in Bala’s table, including the case at five.
[Read both parts of Rognerud’s argument](related-results/AperyRankOneDefectPacket.md#7-later-work).

## Later work

The links below go directly to the passages where other authors discuss
the summer notes.

| Topic | What other authors did |
| --- | --- |
| [Word counts](related-results/A331562UniformRationalDiagonal.md) | [Open Math Agents](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L22-L41) credits the determinant formula in its Lean proof for A331562. The same formula counts residue classes in our [Collatz example](COLLATZ.md). |
| [Odd Apéry moments](related-results/AperyOddMomentPrimeClassification.md) | [Quinn Savitt](https://github.com/QuinnSavitt/bala-oeis-conjectures/blob/ec2431e39909403553d862e3912dbddbd4f1201f/papers/a357512/a357512.tex#L102-L110) describes the prime-index criterion and extends the analysis to composite indices. |
| [Digit cancellation](related-results/A365029AllLevelDigitReduction.md) | [Sarvesh Kapre](https://github.com/lefttosolve2/open-math-agents/blob/d5a7c4d1b791f882e8c950b2ceaf6cfe21fadded/proofs/oeis-a365029.lean#L4-L9) credits the first two levels in a Lean proof for every level of A365029. |
| [Duchon numbers](related-results/ExponentialCoefficientCartierReduction.md#3-a060941) | [Taylor Bereiter](https://github.com/taylorbereiter/sequence-proof-notes/blob/5c58962fd707c2cfffa6219b2ec49ccc52b43477/congruences/duchon-counterexample.md#L13-L25) spotted a counterexample to the recursive conjecture in two values our checker had already computed. |
| [A376466](related-results/A376466OrdinaryTower.md) | [blakestone-x](https://github.com/blakestone-x/math/blob/f36fd2289894a5105747c7986bdf70aa3a91e92b/OEIS/A376466-ordinary-cubic-tower/README.md#L14-L27) and [Taylor Bereiter](https://github.com/taylorbereiter/sequence-proof-notes/blob/5c58962fd707c2cfffa6219b2ec49ccc52b43477/congruences/a376466-ordinary.md#L3-L11) give different proofs for ordinary indices. |

See [Citations and later proofs](CITATIONS.md) for the scope of each result
and links to the proofs.

<a id="portfolio-dashboard"></a>

## Explore the collection

- [Browse the notes by topic](related-results/README.md) to find arguments and their checkers.
- [The result index](RESULT_INDEX.md) records individual statements, reductions and counterexamples.
- [The guide to related results](RELATED_RESULTS.md) explains how each direction grew out of the original problem.
- [The census of 110 OEIS records](related-results/Bala110ProofCampaign.md) tracks the original investigation.

## Status language

The project uses AI assistance. Computations can expose
counterexamples. Each general claim needs a proof.
The [index](RESULT_INDEX.md) describes what each local note establishes.

<details>
<summary>Proof and source labels</summary>

| Label | Meaning |
| --- | --- |
| **Published theorem** | A cited external source proves the statement used here |
| **Audited draft** | A complete argument received a separate machine-assisted exact-text audit; not peer reviewed |
| **Complete unchecked draft** | A complete written proof and checks are present; independent review and priority work remain |
| **Deduction** | An explicit consequence of a broader theorem or proof candidate |
| **Reduction** | A target has been reduced to a smaller unresolved statement |
| **Computational** | Exact finite evidence or a certificate is present, but no general proof is claimed |
| **Framework or synthesis** | Organizes mechanisms or literature without claiming a new theorem |

Source status is recorded separately as **named open problem**,
**explicit source direction**, or **structural follow-on**. A high ranking
never upgrades a proof status.

</details>

## Reproduction

**Offline replay.** With a local copy and Python 3.10 or later, use this
command from the repository root. It runs the original A183068, marked
positions, ace incentives, Collatz and rectangular-box checks.

~~~sh
python3 -I -S -B -X utf8 verification/run_offline.py
~~~

All five use the standard library and local arithmetic. No account, location
lookup, VPN or package download is required. The [offline runner](verification/run_offline.py)
rejects audited socket and child-process calls during these checks. This helps
catch accidental dependencies. [Python audit hooks](https://docs.python.org/3/library/sys.html#sys.addaudithook)
provide no security isolation for untrusted code.

To run individual checks, use any of these commands.

```sh
python3 verification/verify_a183068.py
python3 verification/related/verify_marked_a183068.py
python3 verification/related/verify_ace_incentives.py
python3 verification/related/verify_apery_rank_one_defect.py
python3 verification/related/verify_a331562_uniform_rational_diagonal.py
python3 verification/related/verify_collatz_example.py
```

The [full runner](verification/run_all.py) executes the registered checks.
The [integrity check](verification/check_repository_integrity.py) covers
local links, Markdown fences and the preserved response to Bala.

<a id="current-review-queue"></a>

<details>
<summary>Coefficient questions from the original review queue</summary>

These excerpts describe the local results at the time of the
[October review](https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/README.md#current-review-queue).
See [the December source update](https://github.com/rbajaj5/a183068-supercongruence/pull/127) for later work on A113424 and A229452.

The [coefficient-root theorem](related-results/CoefficientPowerGaussBaseline.md)
proves the
root series on A002897, A008978, and A113424 integral and establishes their
universal \(p^r\) variable-power baseline, while leaving the two genuinely
stronger \(p^{3r}\) conjectures explicitly open.
The [Apéry defect packet](related-results/AperyRankOneDefectPacket.md)
reduces several questions to three relations among four differences and a boundary case.

The follow-on
[Cartier-square reduction](related-results/EulerProductCubicCartierMoments.md)
removes two initial moments from a coefficient estimate. The
[A229452 coefficient-root theorem](related-results/A229452CoefficientRootBaseline.md)
proves that record's all-\(m\) integrality conjecture and all-prime
\(p^r\) towers for both source parameter families while leaving the proposed
cubic gains open. The
[A049505 paired-product theorem](related-results/A049505SymmetricPlanePartitionCongruences.md)
proves all three displayed symmetric-plane-partition congruences from one
stronger prime-power evaluation.

</details>

<a id="repository-structure"></a>
<a id="public-research-policy"></a>

<details>
<summary>Repository structure and research policies</summary>

| Path | Purpose |
| --- | --- |
| [`PROOF.md`](PROOF.md) | Readable core proof |
| [`BALA_VERSION.md`](BALA_VERSION.md) | Preserved response to the proof routes supplied by Peter Bala |
| [`RESULT_INDEX.md`](RESULT_INDEX.md) | Claim-level status ledger |
| [`RANKINGS.md`](RANKINGS.md) | Economist-style portfolio assessment |
| [`RELATED_RESULTS.md`](RELATED_RESULTS.md) | Compact relationship map |
| [`related-results/`](related-results/README.md) | Full follow-on notes |
| [`verification/`](verification/) | Exact checkers and experiments |
| [`AUDIT.md`](AUDIT.md) | Corrections and machine-assisted audits |
| [`DYADIC_POLICY.md`](DYADIC_POLICY.md) | Required checklist for all-prime and ramified claims |
| [`ROE_2ADIC.md`](ROE_2ADIC.md) | Public Roe--Turturean-inspired dyadic packet |
| [`ROE_TURTUREAN_NOTE.md`](ROE_TURTUREAN_NOTE.md) | Short source-facing statement of the finite abelian $2$-target result |
| [`paper/`](paper/README.md) | Compact review manuscript and submission checklist |
| [`output/pdf/`](output/pdf/) | Rendered review copies of repository manuscripts |

[Research workflow](RESEARCH_WORKFLOW.md) · [Original rankings](RANKINGS.md) · [Review checklist](paper/README.md)

1. Cite the originating sequence, conjecture, and prior theorem.
2. Separate theorem, proof candidate, computation, reduction, and analogy.
3. Preserve counterexamples and corrections.
4. Treat negative literature searches as routing evidence, not proof of
   novelty.
5. Require an explicit $p=2$ analysis before calling an all-prime theorem
   complete.
6. Keep verification scripts reproducible and distinguish them from proofs.
7. Promote a claim only through the gates in
   [RESEARCH_WORKFLOW.md](RESEARCH_WORKFLOW.md).

</details>

## Attribution

- Paul D. Hanna created A183068 in December 2010.
- Peter Bala added the factorial-sum formula and supercongruence conjecture in
  July 2024.
- [Ravi Bajaj](https://github.com/rbajaj5) and [Alexander Burns](https://github.com/fqlx) co-authored the original [proof draft](PROOF.md).

Corrections, prior-art references, and specialist reviews are welcome.
