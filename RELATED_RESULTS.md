# Related supercongruence results

[Home](README.md) · [Notes by topic](related-results/README.md) · [Claim index](RESULT_INDEX.md) · [Collatz application](COLLATZ.md)

This guide follows the methods that grew out of the A183068 proof.
Expand a topic to compare the local results and their status at the time of writing.
See [A376466](CITATIONS.md#a376466) for the ordinary tower and
[A060941](CITATIONS.md#a060941) for the subsequent counterexample.
[Citations and later proofs](CITATIONS.md) identify external developments.

## What can pass from one problem to another?

| Starting calculation | Valid comparison | Boundary |
| --- | --- | --- |
| Carries in A183068 | [Adjacent differences become graph coordinates](system/ENE.md#a-graph-that-records-the-difference) | The incidence table forgets the second prime power. |
| Box tripling | [Ordinary, powered and cross differences](system/ARITHMETIC.md) | The three orders can differ even on the same box. |
| Finite-field orbits | [Products of cycles](system/ARITHMETIC.md#positive-cycle-models) | Fixed-point counts can require infinitely many cycles. |
| Gaussian harmonics | [A tensor action and its restriction](experiments/gaussian-prime-gram-zooms/LAGS.md#the-identity) | Root order alone loses signed lags. |
| Shtuka fibers | [Tensoring return maps](system/GEOMETRY.md) | Neither the leg locations nor the arithmetic descent axiom can be read off a determinant in general. |

Use the [research map](system/MAP.md) for the whole collection and the [ledger](RESULT_INDEX.md#eñe-products-and-shtukas) for the status of each comparison.

## Status key

- **Audited draft:** received a separate machine-assisted referee-style audit,
  but is not peer reviewed.
- **Internally rechecked candidate:** the written proof was rederived and its
  checker strengthened, but no independent reviewer has yet audited it.
- **Unchecked candidate:** exact tests pass, but the written proof and
  literature priority still need independent review.
- **Reduction only:** useful progress, not a claimed solution.

## Direct line from A183068

<details>
<summary><strong>Original problem, proof policy and applications</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| A183068 modulo $p^{2r}$ for every prime | The core named conjecture | Audited draft |
| [Cryptography connections](related-results/CryptographyConnections.md) | Applies affine rank laws to an exact privacy-amplification model and derives efficient collisions for direct A183068 residue hashing | Classical application and elementary deduction; exact checks, no new cryptographic primitive |
| [Repository-wide dyadic audit policy](DYADIC_POLICY.md) | Requires every all-prime result to discharge binary normalization, sign, ramification, first-level boundaries, and cancellation explicitly | Editorial proof standard with four repository case studies |
| [Exact affine and matroid hashing laws](related-results/MatroidHashingLaw.md) | Converts the affine Walsh supports from the dyadic defect theorem into exact random-measurement and cross-spectrum collision probabilities | Classical full-rank and Critical-Theorem applications with exact checks; supporting infrastructure, not a stronger congruence |
| [Sofic finite-approximation boundary](related-results/SoficFiniteApproximationBoundary.md) | Separates the classical existence of sofic groups from the new external claim that a nonsofic group exists, and compares finite Hamming models with valuation-controlled towers | Literature and provenance note only; no supercongruence, novelty, or correctness transfer claimed |
| [Ehrhart--Newton prime cutoff](related-results/EhrhartNewtonPrimeCutoff.md) | Converts the claimed sharp volume bound into the exact cutoff $p>(d+1)^d$ above which reduction cannot create a new full-dimensional affine dependence among Newton-polytope lattice points | Exact conditional deduction and sharpness check; source theorem independently unaudited here; no exponent gain claimed |

</details>

<details>
<summary><strong>Bala families and factorial ratios</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Peter Bala's OEIS queue](related-results/BalaOeisSupercongruenceQueue.md) | Proves the A365029 boundary theorem and first two adjacent levels, proves the complete A375178 prime-level odd-power family, and closes the A333593 tower by reduction to Coster and Jacobsthal--Kazandzidis | Three complete elementary proof packets plus published-theorem reductions; priority preliminary |
| [Binomial-quotient cancellation](related-results/BinomialQuotientCancellation.md) | Proves the full two-parameter A357509 tower, the A357568 enhanced tower for all odd primes and all power parameters, and every A364506 row | Complete proof candidate with 2,192 exact checks; priority search preliminary |
| [A288470 double-binomial tower](related-results/A288470OddPrimeTower.md) | Proves the named $p^{2r}$ tower for every odd prime by two carry contributions per missed digit level and termwise adjacent transfer | Complete proof candidate; the $p=2,r=2$ counterexample is exact; priority search pending |
| [A005725 quadrinomial and ratio-coefficient congruences](related-results/QuadrinomialCoefficientOddPrimeTower.md) | Proves the full odd-prime $p^{2r}$ tower by a two-factor discard-and-rescale argument and closes the page's separate prime-level $p^3$ conjecture by cancellation to $(1+x)/(1-x)$ | Complete elementary proof candidate with 445 exact checks; priority search pending |
| [A260667 prime-boundary congruence](related-results/A260667PrimeBoundary.md) | Expands the inner binomial kernel at $x=p-1$ and evaluates two weighted harmonic sums to prove $a(p-1)\equiv1\pmod {p^3}$ | Complete elementary proof candidate with 349 exact checks; priority search pending |
| [Mixed-step coefficient tower](related-results/MixedStepCoefficientQuadraticTower.md) | Proves a three-parameter $p^{2r}$ coefficient theorem whenever the two step sizes are prime units; A246437 is the $(3,2,1)$ specialization | Complete elementary proof candidate with 798 exact checks; priority search pending |
| [A141057 multinomial-power tower](related-results/MultinomialPowerFrobeniusTowers.md) | Proves the named $p^{3r}$ tower, strengthens it to $p=3$, and establishes a coefficientwise Frobenius theorem for every number of parts and every power at least three | Complete elementary proof candidate with 12,036 exact checks; binary boundary explicit; priority search preliminary |
| [Odd-unit block towers](related-results/OddUnitBlockFrobeniusTowers.md) | Proves A091527 and A262732 together and extends them to every coefficient family $[x^N]\,((1+x)^m/(1-x)^{m-2})^N$ | Complete elementary proof candidate with 806 exact checks; $p=2,3$ failures explicit; priority preliminary |
| [Dixon--Legendre half-binomial towers](related-results/DixonLegendreHalfBinomialTowers.md) | Proves A275652 and A275654 together and extends them to every integer parameter in one Legendre-coefficient family | Complete elementary proof candidate with 961 exact checks; $p=2,3$ failures explicit; priority preliminary |
| [A364173 integrality and half-binomial tower](related-results/A364173IntegralHalfBinomialTower.md) | Proves the source page's global integrality conjecture and its complete $p^{3r}$ tower by combining a floor-defect lemma with six adjacent binomial transfers | Complete elementary proof candidate with 487,211 exact checks; small-prime failures explicit; priority preliminary |
| [Integral coefficient roots and Gauss baseline](related-results/CoefficientPowerGaussBaseline.md) | Proves the coefficient-root series on A002897, A008978, and A113424 integral, gives their exact Lagrange bridge, and proves the universal all-prime $p^r$ variable-power tower | Local baseline. [Later work on A113424](https://github.com/rbajaj5/a183068-supercongruence/pull/127) |

</details>

<details>
<summary><strong>Apéry numbers, constrained words and generating functions</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Apéry enhanced-congruence packet](related-results/AperyRankOneDefectPacket.md) | Proves that five derived OEIS records and their nonlinear companions reduce exactly to three linear adjacent-defect relations for the two Apéry sequences | Algebraic reduction with 260 checks. [Later proofs](related-results/AperyRankOneDefectPacket.md#7-later-work) |
| [110-record Bala proof campaign](related-results/Bala110ProofCampaign.md) | Tracks every record in the reproducible census separately, with route, status, evidence, and next action | [August snapshot and counts](related-results/Bala110ProofCampaign.md#current-disposition) |
| [Balanced-matrix coefficient tower](related-results/BalancedMatrixCoefficientQuadraticTower.md) | Proves a coefficientwise quadratic Frobenius theorem for balanced matrix coefficients and closes A124435 through an Eisenstein matrix fixed up to transposition | Complete elementary proof candidate; 94 exact checks; exponent sharp and the ternary obstruction explicit |
| [A244973 linear--quadratic Frobenius reduction](related-results/A244973QuadraticFrobeniusReduction.md) | Rewrites Sun's conjecture as a signed multinomial period and reduces it exactly to the combined first two terms of one bivariate Dwork logarithm | Exact reduction with 113 checks; the two terms are separately one power short at the first higher boundary |
| [A331562 uniform rational diagonal](related-results/A331562UniformRationalDiagonal.md) | Represents every fixed row as the diagonal of one path-matrix determinant ratio and rewrites the cubic tower as a continuant Frobenius coefficient estimate | Exact reduction. [Later Lean proof of the all-row congruence](related-results/A331562UniformRationalDiagonal.md#6-later-work) |
| [A079489 Lagrange-kernel reduction](related-results/A079489LagrangeKernelReduction.md) | Applies Lagrange inversion to both the algebraic series and its reverted companion, reducing all integral parameters to one signed-binomial kernel | Exact reduction with 895 checks; rational prefactors and singular slopes are explicit, while the normalized cubic estimate remains open |
| [Exponential-coefficient Cartier reduction](related-results/ExponentialCoefficientCartierReduction.md) | Expresses every adjacent variable-power Euler-transform difference through one exact Cartier defect and specializes it to A060941, A362722, and A362733 | Exact reduction with 448 structural checks and 12 tower checks; the required quadratic/cubic defect bounds remain open |
| [A376 Apéry-companion reduction](related-results/A376AperyCompanionReduction.md) | Closes every stated A376458 modulus, refutes A376466's shifted tower, and reduces its surviving ordinary tower to one scaled Cartier boundary | Partial resolution with exact checkers; A376466's final scaled-boundary cancellation remains open |
| [A376466 ordinary-tower two-moment reduction](related-results/A376466OrdinaryTower.md) | Cancels the first harmonic defect, isolates the reciprocal first and second moments, and proves Cartier descent on every unit digit | Conditional proof after the scaled boundary (8b); 10,456 exact checks, no promotion in the campaign ledger |
| [Franel-companion constant-term reduction](related-results/FranelCompanionConstantTermReduction.md) | Places A362676 and both integer-parameter A363985 families in one exact two-variable kernel and isolates the missing cubic Cartier contraction | Exact reduction with 1,282 identity/tower checks; 914 sharp cases; both records move from wholly open to partial |
| [Adjacent-binomial meander-row towers](related-results/MeanderAdjacentBinomialTowers.md) | Proves all three intended A198060 families by one symmetric adjacent-binomial shell theorem; closes A198256 and A198258 and explains the latter's extra ternary prime | Complete elementary proof candidate with 1,304 exact checks; A198060's printed exponent typo still needs an editorial correction |
| [Catalan--Schröder Taylor-truncation reduction](related-results/TaylorTruncationCoefficientReduction.md) | Reduces seven OEIS records to two exact rational-prefactor coefficient families and isolates the two Cartier estimates sufficient for the Catalan cubic tower | Partial: exact identities and exact checks; the displayed Cartier estimates and the Schröder Gaussian-prefactor analogue remain open |
| [Apéry odd moments at the prime boundary](related-results/AperyOddMomentPrimeClassification.md) | Gives a single $p^4$ expansion proving A357510 and exactly classifying the exceptional primes for every positive odd Apéry moment | Proof candidate including $U_5$ for indices $n$ coprime to six. [Later work](CITATIONS.md#odd-apéry-moments) |
| [First two A365029 levels](related-results/A365029FirstTwoLevels.md) | Establishes the $p^3$ and $p^6$ adjacent congruences by shifted scaling and one- and two-digit reciprocal-square cancellation | Local proof draft for two levels. [Later proofs of the full tower](CITATIONS.md#a365029) |

</details>

<details>
<summary><strong>Literature, Frobenius and Gaussian arithmetic</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Supercongruence literature and Bala--OEIS census](related-results/SupercongruenceLiteratureCensus.md) | Routes the 110-record Bala/OEIS search corpus through Coster, Straub, Dwork, Landau, harmonic-sum, $p$-adic gamma, and $q$-microscope methods; separates published instances from consolidated open families | Reproducible literature map; negative searches are not priority certificates |
| [Gaussian generalization map for the Bala queue](related-results/BalaGaussianGeneralizationMap.md) | Classifies all 110 census records into finite-sum twist, constant-term, factorial/block, modular-product, and derived routes; separates coefficient extension, Frobenius twist, and prime-ideal theorems | Exhaustive routing map; not a theorem or novelty certificate |
| [Arithmetic Frobenius packets](related-results/ArithmeticFrobeniusPacketFramework.md) | Places all five Bala census routes in one number-field and prime-ideal framework; proves local-to-global assembly, fiberwise aggregation, packet closure, an arbitrary-depth valuation budget, a finite-field orbit law, and the exact split-Gaussian null-line divisor formula | Complete elementary framework with 158,755 exact checks; it routes all 110 records but does not claim to prove them |
| [Bala Gaussian-twist pilot](related-results/BalaGaussianTwistPilot.md) | Tests A005260, A005259, and A333592 under the split/inert $i^k$-twist and gives exact witnesses showing that a cubic untwisted exponent need not survive twisting | 195 exact tests; computational triage, not a proof |
| [Binomial-power polynomial Frobenius theorem](related-results/BinomialPowerFrobeniusTheorem.md) | Proves the coefficientwise $X\mapsto X^p$ tower for every power $m\ge3$, including split/inert Gaussian twists and the prime-specific multiplicity bonus $v_p(m)$ | Complete elementary deduction with 8,220 exact checks; priority not established |
| [Quadratic A005259/A333592-family polynomial towers](related-results/QuadraticGaussianQueueTheorem.md) | Proves the coefficientwise $p^{2r}$ Frobenius law for A005259 and every positive parameter pair in the A333592 family, including the ramified binary cross-twist | Complete classical-scaling deduction with 11,230 exact checks; the full positive family is separately cubic by the prefix theorem |

</details>

<details>
<summary><strong>Cyclotomic methods, Euler products and plane partitions</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Cyclotomic coefficient-pair theorem](related-results/CyclotomicCoefficientPairTheorem.md) | Proves the A228960 and A350383 $p^{2r}$ conjectures coefficientwise and gives their Gaussian split/inert specializations | Complete elementary proof candidate with 6,228 exact checks; $p=3$ boundary and broader open principle stated explicitly |
| [Colored Euler-product Frobenius theorem](related-results/EulerProductGaussianTower.md) | Proves a coefficientwise $p^{2r}$ tower for arbitrary multicolored integral Euler products weighted by $m^d$, $d\ge1$; closes A281267, contains Bala's product packet and the A380290 quadratic baseline, and supplies an exact cubic logarithmic identity and split/inert Gaussian twists | Complete elementary proof candidate with 1,663 exact checks; A380290's stronger untwisted cubic conjecture remains open |
| [Modular-product prime-coefficient packet](related-results/ModularProductPrimeCoefficientPacket.md) | Proves every displayed congruence on A008485, A008705, A270913, and A270919 by one logarithmic lemma; specializes the Euler-product theorem to close A255672, A270922, and A270924; supplies four quadratic baselines | Complete elementary packet with 256 exact checks; the two follow-ons complete A049505 and A008793 |
| [A229452 coefficient root](related-results/A229452CoefficientRootBaseline.md) | Proves the all-$m$ exponential series integral, identifies its canonical equal-block multinomial root, and gives an all-prime $p^r$ tower for both source parameter families | Local baseline. [Later work on A229452](https://github.com/rbajaj5/a183068-supercongruence/pull/127) |
| [A245926 algebraic coefficient tower](related-results/A245926AlgebraicCoefficientTower.md) | Proves the record's conjectural coefficient representation by an exact Lagrange-reversion calculation, then proves its quadratic tower from the cyclotomic support $\{1,2,3\}$ | Complete elementary proof candidate with 6,905 exact checks; independent review and priority audit pending |
| [A049505 symmetric-plane-partition congruences](related-results/A049505SymmetricPlanePartitionCongruences.md) | Pairs the product exactly, proves $a(p^r)\equiv2^{(p^r+1)/2}\pmod {p^3}$, and derives all three source conjectures | Complete elementary proof with 229 exact checks; priority not claimed |
| [A008793 cube-plane-partition tower](related-results/A008793CubePlanePartitionTower.md) | Splits the paired MacMahon product into an exact preceding-level power and a reciprocal unit block, proving the nonlinear all-prime $p^{4r}$ tower | Complete elementary proof candidate with 455 exact checks; priority not claimed |
| [Rectangular boxes at every prime](related-results/RectangularBoxFourthPower.md) | Gives an elementary proof of A352656 Conjecture 1 and the exact two-power loss in the quotient for three odd sides at 2 | [Audited draft and prior work](related-results/RectangularBoxAudit.md) with 14,196 modular checks |
| [Exact valuations for rectangular boxes](related-results/RectangularBoxValuations.md) | Determines the orders of the count, quotient minus one and difference at every prime and level | [Audited draft](related-results/RectangularBoxValuationAudit.md) with 14,196 valuation checks and both classical Wolstenholme primes |
| [Rectangular box valuations across levels](related-results/RectangularBoxLevelLaw.md) | Gives a closed form in the level with fixed $p$-adic parameters, a uniform degree bound and an eventual slope independent of shape | [Audited draft](related-results/RectangularBoxLevelAudit.md) with 75,984 residue classes checked |
| [Full coefficients of the box polynomial](related-results/RectangularBoxElementaryBarrier.md) | Proves that a nonzero root prevents a uniform elementary formula for all coefficients in the sides | [Audit and prior work](related-results/RectangularBoxElementaryAudit.md) |
| [Individual coefficients at one box](related-results/RectangularBoxFixedValues.md) | Relates the constant term to an odd zeta value and excludes specific roots and bounded algebraic values | [Audited partial answer](related-results/RectangularBoxFixedAudit.md) with a separate conditional extension |
| [Unrestricted elementary values](related-results/RectangularBoxElementaryValues.md) | Reduces membership to bounded expression size across all precisions and proves a [limitation of finite data](related-results/RectangularBoxPerturbation.md) | [Audited partial results](related-results/RectangularBoxExpressionAudit.md). Individual nontrivial values remain open |
| [Exact MacMahon recurrence](related-results/RectangularBoxMacMahonRecurrence.md) | Recovers coefficient digits and gives [finiteness at bounded denominators](related-results/RectangularBoxBoundedDenominators.md) and [limits on translated zeros](related-results/RectangularBoxRootTranslates.md) | [Audited partial results](related-results/RectangularBoxRecurrenceAudit.md). Expression growth remains open |
| [Full rational MacMahon shift](related-results/RectangularBoxFullShift.md) | Proves [independence of coefficient functions](related-results/RectangularBoxIndividualFunctions.md), [sparse integer matches](related-results/RectangularBoxSparseExpressions.md) and [simplicity of rational zeros](related-results/RectangularBoxRationalDerivatives.md) | [Audited drafts](related-results/RectangularBoxFullShiftAudit.md). Fixed-box growth remains open |
| [Exceptional integer pairs](related-results/RectangularBoxExceptionalPairs.md) | Bounds exact matches for short roots and whole coefficient lists using [algebraic curve exclusion](related-results/RectangularBoxRootCurves.md) | [Audit and checks](related-results/RectangularBoxExceptionsAudit.md). Isolated matches remain possible |
| [Rectangular box coefficient formulas](related-results/RectangularBoxCoefficients.md) | Computes the content, degree and any coefficient residue by interpolation and determinants | [Audit and conditional rational obstruction](related-results/RectangularBoxCoefficientAudit.md) |
| [Rectangular boxes at 3](related-results/RectangularBoxesAt3.md) | Extends the extra power of 3 from cubes to arbitrary rectangular boxes and gives the exact exponent at each step | Complete proof draft with 5,700 checks |
| [Comparing box counts](related-results/BoxTriplingComparisons.md) | Derives higher orders by cancellation of distance moments, extends the construction to finite differences and gives a three-strand counterexample | Complete unchecked draft with [exact checks](verification/related/verify_box_tripling_comparisons.py) |

</details>

<details>
<summary><strong>Coefficient families and boundary cases</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Two-parameter coefficient-framing tower](related-results/CoefficientFramingCubicTower.md) | Proves A002003, A348410, A351857, A352373, A370101, and A370102 by one elementary Cartier argument | Complete proof candidate with 5,473 exact checks; independent review pending |
| [A119258 rays and Chebyshev coefficient packet](related-results/BalaAugustCoefficientPacket.md) | Proves the integral-slope framing extension, all A119258 ray towers, Bala's Chebyshev family, and five named OEIS cases; gives the exact Bernoulli defect refuting a proposed $p^5$ bonus | Complete proof candidate with 940 exact checks; A333473 and the corrected negative-binomial tower are closed in the follow-ons |
| [Full A333473 algebraic-family tower](related-results/A333473AlgebraicFamilyTower.md) | Proves the $p^{2r}$ tower for every positive $(R,S)$ member by a coefficientwise Lagrange-summand transfer | Complete elementary proof candidate with 91,260 exact checks; all odd primes, including parameter primes |
| [Full index-dependent companion towers](related-results/IndexDependentCompanionPrimeBoundary.md) | Proves the $p^{3r}$ towers for both surviving August substitution families by parity-doubling reciprocal blocks and shifted kernels | Complete proof candidate for every $p\ge5$ with 19,758 checks |
| [Mixed negative-binomial prefix towers](related-results/MixedNegativeBinomialCubicTower.md) | Proves the $p^{3r}$ tower for arbitrary positive upper slopes and linear cutoff by a two-variable Cartier argument; closes Bala's mixed sum and every positive-parameter A333592 member | Complete proof candidate for $p\ge5$ with 1,640 exact checks; the first ternary boundary is classified separately |
| [Prime-three negative-binomial boundary](related-results/PrimeThreeNegativeBinomialBoundary.md) | Computes the exact normalized first defect, proves the universal all-level renormalization, propagates the maximal cubic subclass containing Bala's sum, and exhibits a valuation-two obstruction outside it | Complete elementary theorem with 36,929 exact checks |
| [Counterexample to the rational-framing theorem](related-results/RationalFramingCounterexample.md) | Exhibits a global period-four rational 2-sequence for which the printed weighted-harmonic and cubic-framing conclusions both fail at $p=5$ | Complete exact counterexample with 3,620 checks; specialist review and author notification pending |
| [Dyadic hypercube defect](related-results/DyadicHypercubeDefect.md) | Proves the sharp binary law $e(1)=1$, $e(r)=2r$ for $r\ge2$, and identifies the exact first-level modulus-$4$ obstruction as a quadratic Boolean map on the two coefficient-bit layers | Complete elementary theorem with exact checks; standard $2$-derivation infrastructure and no priority claim |

</details>

<details>
<summary><strong>Scaling, limits and lattice walks</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Landau-depth synthesis](related-results/LandauDepthSupercongruenceSynthesis.md) | Extracts the carry-and-scaling argument into a computable criterion; gives an infinite all-prime $p^{2r}$ family containing A183068 and an all-prime $p^{3r}$ subfamily | Internally rechecked candidate |
| [q-calculus and cyclotomic supercongruences](related-results/QCalculusCyclotomicSupercongruences.md) | Lifts Landau depth to an exact cyclotomic filtration; proves a universal square-cyclotomic q-congruence and an explicit corrected cubic q-congruence. The $(4,2)$ case is a q-lift of A183068 | Complete elementary deductions with exact polynomial checks; priority preliminary |
| [Frobenius quotients of constant-term sequences](related-results/FrobeniusQuotientConstantTerms.md) | Proves the universal first-order expansion, identifies the additional rank-one condition behind the Cooper law, and gives exact counterexamples showing that unique-interior Dwork congruences neither imply that pairing nor apply to the displayed A183068 polynomial | Complete elementary theorem and boundary certificates; no novelty claim |
| [p-adic Arzelà--Ascoli framework](related-results/PadicArzelaAscoliSupercongruenceTowers.md) | Shows that every uniform supercongruence tower has a quantitative vertical limit; the Banach contraction $x\mapsto px$ proves that the nonconstant A183068 limit cannot extend continuously to all of $\mathbb Z_p$, while the normalized defects satisfy exact quadratic scaling and are uniformly equicontinuous at zero | Complete elementary framework and obstruction |
| [Gaussian Frobenius twists](related-results/GaussianFrobeniusTwists.md) | Lifts a termwise supercongruence to roots-of-unity weights; the $i^k$-twist detects split versus inert primes in $\mathbb Z[i]$ | Unchecked candidate |
| [Finite lattice-walk Frobenius congruences](related-results/LatticeWalkFrobeniusCongruences.md) | Applies trace-sequence Gauss congruences to finite transfer matrices, gives Gaussian and Eisenstein split/inert tables, and proves a uniformizer-power ramified extension at $1+i$ and $1-\omega$ | Complete elementary theorem; unramified part is standard infrastructure, ramified priority not established |
| [Walsh-chaos congruences for planar noise and Y](related-results/BlackNoiseWalshCongruences.md) | Uses global color-reversal symmetry to remove every even Walsh level and force a $3r-2$ adjacent-scale congruence at every Gaussian prime; the triangular Y winner supplies a total signed observable with an exact majority-block renormalization | Complete unchecked elementary arithmetic theorem with exhaustive Y checks through side length 5; Hex/Y topology is classical and no continuum black-noise implication is claimed |
| [Chowla--Dwork--Evans split-prime defect](related-results/ChowlaDworkEvansSplitDefect.md) | Rewrites their published modulo-$p^2$ lift of Gauss's binomial congruence as an exact normalized defect and exceptional-prime criterion | Published theorem plus exact corollary; no novelty claim |

</details>

The Landau-depth synthesis is the most important direct generalization. It
explains which part of the A183068 proof is special and which part is reusable.

## Neighboring literature reached by the method

<details>
<summary><strong>Finite groups and related counting problems</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Zhang four-matrix counterexample](related-results/ZhangFourMatrixCounterexample.md) | Gives four $2\times2$ rank-one projectors that violate Zhang's Conjecture 4.1 by the exact factor $1+\sqrt2$; proves dimension minimality and an interval of positive-definite counterexamples | Complete exact counterexample and checker; parent four-factor Recht--Ré problem remains separate; priority provisional |
| [Catalan ballot-power audit](related-results/CatalanBallotPowerSupercongruenceAudit.md) | Unifies the parallel $p^{3r}$ conjectures for A183069, A361889, and A361892, reduces A003161/A003162 to its cubic member, and records sharp computational refinements at $2$ and $3$ | Reduction plus computational target: 2,799 exact checks, no proof of the common tower or novelty claim |
| [Roe--Turturean $2$-adic lifting packet](ROE_2ADIC.md) | Gives a finite-input comparison case for compatible $2$-adic lifting, identifies the source shear with a tower of outer Dehn twists, and computes exact affine filtrations and finite-target counts | Complete elementary deductions and source audit with eleven exact checkers; no correction or novelty claim |
| [Finite abelian $2$-target counts](related-results/GQ2FiniteAbelianCounts.md) | Uses the Roe--Turturean abelianization to solve the finite abelian $2$-group subcase of their explicit-counting question; isolates the same finite-shadow/uniform-lift architecture used in dyadic supercongruences | Complete elementary formula with exhaustive checks through target order $2^8$; no novelty claim |
| [Dihedral $2$-target counts](related-results/GQ2DihedralCounts.md) | Evaluates the Roe--Turturean relator in rotation/reflection coordinates and solves the first nonabelian family of their explicit-counting question | Complete elementary formula with exhaustive checks through $D_{128}$; no novelty claim |
| [Generalized-quaternion $2$-target counts](related-results/GQ2QuaternionCounts.md) | Adds the central reflection square to the dihedral coordinate method and obtains the complete quaternion tower, including the exceptional $Q_8$ and $Q_{16}$ levels | Complete direct formula with exhaustive checks through $Q_{128}$; published enumeration exists, so this is a new derivation rather than a priority claim |
| [Semidihedral and modular $2$-target counts](related-results/GQ2MaximalCyclicCounts.md) | Completes the nonabelian maximal-cyclic families by varying the index-two action in the same relator calculation | Complete direct derivation and exact certificate; the enumeration was published by Ito--Yamagishi, so no novelty claim |
| [Extraspecial rank obstruction](related-results/GQ2ExtraspecialObstruction.md) | Shows that every extraspecial target of order at least $32$ needs four or more generators and therefore cannot be a quotient of the three-generated maximal pro-$2$ source | Complete elementary obstruction; closes the pure-target branch without enumeration |
| [Dyadic Dehn-twist conjugacy moments](related-results/DyadicDehnTwistConjugacyMoments.md) | Classifies the affine images of nonzero twists by $2$-adic depth and converts their conjugacy-shell sizes into the exact lift $D_{m+1,j}-2D_{m,j}=2^{jm}$ | Complete elementary deduction with exhaustive finite-quotient checks; no novelty claim |

</details>

<details>
<summary><strong>Frobenius, determinants and finite fields</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [All-degree weighted-lift collision theorem](related-results/WeightedLiftCollisionSynthesis.md) | Extracts the common tangent-curve mechanism in every generic degree; gives the genus ladder, zeta decomposition, and universal corrected $2r-2$ tower | Complete theorem with cross-degree exact checks; literature priority provisional |
| [Finite-field counts for the Fable Jacobian counterexample](related-results/JacobianCounterexampleFiniteFieldCounts.md) | Converts the marked-root cubic description into complete factorization statistics, an exact collision zeta function, and a characteristic-$3$ adjacent-extension gain | Complete elementary theorem with exact prime-field and extension-field checks; literature priority provisional |
| [Primitive collision orbits and Bala exponents](related-results/JacobianCollisionEulerOrbitBridge.md) | Separates adjacent field-extension levels from Bala's multiplicative index levels; proves that a $p^{hr}$ tower is exactly $p^{(h-1)r}$-divisibility of primitive orbit counts, gives $p^{2r}$-packet divisibility for realizations of the Apéry and fourth-order Franel sequences, then shows the degree-three Jacobian collision scheme is sharp only at the ordinary Gauss level | Complete classical synthesis plus a new repository interpretation and obstruction; 4,192 exact checks and no novelty claim for the Dold/Gauss dictionary |
| [Crystalline-locus support and Frobenius packets](related-results/CrystallineLocusSupportFrobeniusBridge.md) | Composes the Kansal--Levin--Savitt classification of $p$-bounded crystalline-locus inclusions with the Dold/Gauss orbit dictionary; proves the exact local codimension budget and separates support order, primitive degree multiplicity, and stack structure | Complete synthesis with 10,148 exact checks; the cited classification and Dold dictionary are inputs, no new supercongruence or priority claim |
| [Degree-four Jacobian Frobenius obstruction](related-results/JacobianDegreeFourFrobeniusObstruction.md) | Extends collision counting to Gallagher's quartic lift; quadratic Artin factors explain failure of raw adjacency, while two-step and corrected towers recover exact valuations | Complete elementary theorem with exact prime-field and extension-field checks; literature priority provisional |
| [Degree-five elliptic Frobenius packet](related-results/JacobianDegreeFiveEllipticFrobenius.md) | Continues Gallagher's lift to degree five; the tangent locus becomes a plane cubic and a non-CM elliptic trace enters the collision zeta function | Complete theorem with exact prime-field, extension-field, and tower checks; literature priority provisional |
| [Hyperdeterminant Fourier packet](related-results/HyperdeterminantFourierSupercongruence.md) | Shows what changes when the relative-invariant scaling weight has index two: square/nonsquare fibers produce a Gauss packet whose paired product satisfies a sharp $8(r-1)$ adjacent-extension supercongruence; the [entropy profile](related-results/HyperdeterminantEntropyProfile.md) gives exact Rényi, divergence, variation, and convolution laws | Complete elementary theorem and entropy corollaries with exact checks; classical ingredients, paired formulation apparently new; priority provisional |
| [Finite-field Pfaffian bias](related-results/FiniteFieldPfaffianBiasSupercongruence.md) | Extends the rank-deficiency mechanism from determinant to Pfaffian: high-degree cancellation gives $q^{-3}$ bias and the first low-degree coefficient gives a sharp $(m^2-m+1)(r-1)$ valuation | Complete elementary theorem with exact checks; rank counts classical, sharp valuation formulation apparently new; priority provisional |
| [Finite-field determinant bias](related-results/FiniteFieldDeterminantBiasSupercongruence.md) | Replaces the smallest-singular-value obstruction by exact rank deficiency over $\mathbf F_q$; opposite ends of one character-sum polynomial give a non-asymptotic bias bound and a sharp adjacent-extension supercongruence | Complete elementary theorem with exact checks; the count is classical, while the sharp valuation formulation appears new in a targeted search; priority provisional |

</details>

<details>
<summary><strong>Gaussian analogues and exceptional primes</strong></summary>

| Result | Relationship | Status |
| --- | --- | --- |
| [Cubic $(\eta)$ congruence at $p=3$](related-results/EtaPrime3CubicExtension.md) | Uses the same valuation-versus-scaling budget to address a small prime omitted from a published theorem | Unchecked candidate |
| [Bhatt--Singh/Dwork period synthesis](related-results/BhattSinghDworkPeriodSupercongruence.md) | Connects the Fermat Calabi--Yau $F$-pure-threshold tower to the diagonal period $A_d(n)=(dn)!/(n!)^d$, proving an all-prime adjacent-scale bound with a uniform $v_p(d!)$ gain | Complete elementary deduction with exact checks; no novelty claim |
| [Gaussian Wolstenholme citation network](related-results/GaussianWolstenholmeCitationNetwork.md) | Applies related residue-block ideas in Gaussian-integer arithmetic; contains a Gaussian Lucas proof candidate, a polynomial-product proof candidate, and a corrected reciprocal-power statement | Unchecked candidate |
| [Gaussian Lucas canonical products](related-results/GaussianLucasCanonicalProducts.md) | Recasts the inert and ramified proofs as local analytic products, proves the normalized ramified block is a bijective disk isometry, and identifies the split-prime normalization problem | Proved local theorem plus open research program |
| [Gaussian product dynamics](related-results/GaussianProductDynamicsConjectures.md) | Deduces the return valuation and lifts the uniform cycles to a compatible isometric conjugacy to addition | Proof draft using the ramified moment estimates; analytic case separate |
| [Gaussian Lucas literature puzzle](related-results/GaussianLucasLiteraturePuzzle.md) | Places the product theorem beside Dwork/Frobenius theory, generalized factorials, and compatible $p$-adic dynamics, while separating direct links from analogies | Literature map |
| [Gaussian power-sum conjectures](related-results/GaussianPowerSumConjectures.md) | Proves the printed $p=3,5$ formulas and gives exact counterexamples to two broader claims in a recent source | Unchecked candidate |
| [Higher-degree finite-field box polynomials](related-results/HigherDegreeFiniteFieldBoxPolynomials.md) | Extends the Gaussian polynomial mechanism to arbitrary finite-field degree by Boolean Möbius inversion | Unchecked candidate; likely classical infrastructure |
| [Gaussian citation-network boundary report](related-results/GaussianCitationNetworkBoundaryReport.md) | Records rigorous reductions for Gaussian Erdős--Moser and identifies the classical Wolstenholme-prime obstruction | Reduction only |
| [Binary $s_{18}$ problem](related-results/S18TwoAdicReduction.md) | Reduces a published binary supercongruence to one sharpened scaling lemma and gives a counterexample to a tempting factor-by-factor proof | Reduction only |
| [Cooper level-11 rare primes](related-results/CooperLevel11RarePrimes.md) | Starts from the Lucas theorem of Beukers--Tsai--Ye, isolates the $n=1$ obstruction, and reformulates an 8,300-case first-order law as a rank-one Cartier lift modulo $p^2$; proving it would settle both parts of Cooper's Conjecture 11.2. It also finds a stronger three-branch base-$3$ recursion modulo $9$ in 30,003 exact checks and rejects the naive $X_0(11)$ trace-$2$ explanation | Existing proved modulo-$p$ foundation plus reproducible modulo-$p^2$ theorem targets; the new identities remain unproved |

</details>

These neighboring results are not all logical consequences of A183068. Their
connection is methodological: $p$-adic residue strata supply vanishing, and a
scaling or translation map controls the surviving terms.

## Gaussian-prime terminology

For a concise public entry point, see
[Kalinin's Gaussian Lucas congruence](GAUSSIAN_LUCAS.md).

Gaussian integers are numbers $a+bi$ with $a,b\in\mathbb Z$. A Gaussian
prime is an irreducible element of this ring. Ordinary primes
$p\equiv3\pmod4$ remain prime (are *inert*), while primes
$p\equiv1\pmod4$ split; for example,

```math
5=(2+i)(2-i).
```

The Gaussian work above concerns congruences in this enlarged arithmetic. It
does not claim a result about the distribution of Gaussian primes or an
immediate cryptographic application.

## Communication policy

Cite the specific note and its proof status. The [audit log](AUDIT.md)
records corrections, and [the research workflow](RESEARCH_WORKFLOW.md)
describes how proof candidates are reviewed.
