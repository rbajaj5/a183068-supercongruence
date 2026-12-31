# A guide to the research notes

[Home](../README.md) · [The comparison](README.md) · [Claims and proof status](../RESULT_INDEX.md) · [Sources](../CITATIONS.md)

[Traces](#traces-and-orbits) · [Gram clouds](#gram-clouds) · [Boxes](#boxes-and-plane-partitions) · [Sequences](#sequences-and-coefficients) · [Local arithmetic](#local-arithmetic) · [Other questions](#other-questions) · [Research history](#research-history)

Follow a question across the notes, or search for a sequence number. Use the claim index to check the status of each argument. The [arithmetic chapter](ARITHMETIC.md) compares the two kinds of difference. The [eñe chapter](ENE.md) fixes the signs of the ghost coordinates. The [geometry chapter](GEOMETRY.md) explains what additional data a shtuka carries.

## Traces and orbits

### What can an orbit count tell us?

Begin with the divisor sum for fixed points. Primitive orbit counts explain the divisibility of its ghosts. The support example shows how distinct geometric objects can give the same counts.

- [Collision orbits and the higher Dold criterion](../related-results/JacobianCollisionEulerOrbitBridge.md) · [Crystalline loci and identical supports](../related-results/CrystallineLocusSupportFrobeniusBridge.md)
- [Adams operations and Haar projection](../related-results/AdamsHaarRepresentationGaussTowers.md) · [Lattice walks and finite transfer matrices](../related-results/LatticeWalkFrobeniusCongruences.md)
- [Group rings and torsion](../related-results/NonSoficGroupRingGaussBoundary.md) · [Limits of finite approximation](../related-results/SoficFiniteApproximationBoundary.md)

### Counting over field extensions

Here the index can be an extension degree. Keep the characteristic of the ground field separate from the prime that multiplies this degree. The examples show when an extra Frobenius eigenvalue changes the congruence.

- [Finite-field collision counts](../related-results/JacobianCounterexampleFiniteFieldCounts.md) · [Weighted lifts in every degree](../related-results/WeightedLiftCollisionSynthesis.md)
- [Quartic obstruction](../related-results/JacobianDegreeFourFrobeniusObstruction.md) · [Quintic elliptic contribution](../related-results/JacobianDegreeFiveEllipticFrobenius.md)

### When does a determinant give a trace?

For a fixed matrix $F$, the polynomial $\det(I-TF)$ encodes the traces of its powers. A distribution of values of a polynomial on random inputs asks a different question. These notes concern the second setting.

- [Determinant bias](../related-results/FiniteFieldDeterminantBiasSupercongruence.md) · [Pfaffian bias](../related-results/FiniteFieldPfaffianBiasSupercongruence.md) · [Higher-degree box polynomials over finite fields](../related-results/HigherDegreeFiniteFieldBoxPolynomials.md)
- [Hyperdeterminant Fourier analysis](../related-results/HyperdeterminantFourierSupercongruence.md) · [Entropy of hyperdeterminant values](../related-results/HyperdeterminantEntropyProfile.md)

## Gram clouds

### From local factors to harmonic lags

Read the local determinant first, then compare the order of vanishing at zero lag with the operator retained at a nonzero lag. The harmonic index advances a phase. It need not be a field extension degree.

- [Angular family and alternation](../experiments/gaussian-prime-gram-zooms/HECKE.md) · [What one determinant recovers](../experiments/gaussian-prime-gram-zooms/LOCAL.md)
- [Framed factors, grammar and covariance](../experiments/gaussian-prime-gram-zooms/ENE.md) · [The identity at every lag](../experiments/gaussian-prime-gram-zooms/LAGS.md) · [Audit questions](../experiments/gaussian-prime-gram-zooms/GROK_LAGS.md)
- [Rare breaks in alternation](../experiments/gaussian-prime-gram-zooms/SMALL.md) · [Resampling the angular sign](../experiments/gaussian-prime-gram-zooms/NOISE.md) · [Split primes and the Gaussian unit root](../experiments/gaussian-prime-gram-zooms/CM_REFINEMENT.md)

### How much depends on the grid?

These experiments measure the effect of rounding, rotation, choice of controls and ranking rules. A tensor identity for the rounded counts cannot decide whether a prime grid beats a matched control.

- [Gram clouds and rotation](../experiments/gaussian-prime-gram-zooms/README.md) · [Tail and precision checks](../experiments/gaussian-prime-gram-zooms/TAILS.md) · [Grid shifts and Ising smoothing](../experiments/gaussian-prime-gram-zooms/ISING.md)
- [Three noisy views](../experiments/gaussian-prime-gram-zooms/NEIGHBORS.md) · [Equal search budgets](../experiments/gaussian-prime-gram-zooms/BUDGET.md) · [Viscosity rankings on held-out points](../experiments/gaussian-prime-gram-zooms/viscosity/README.md)

## Boxes and plane partitions

### Tripling, doubling and deletion

The powered difference compares a count with a power of the previous count. Check the unit quotient separately, especially at two. A hole can change the induced order and destroy the congruence.

- [A008793 cubes](../related-results/A008793CubePlanePartitionTower.md) · [A049505 symmetric partitions](../related-results/A049505SymmetricPlanePartitionCongruences.md) · [Square bases](../related-results/SymmetricBoxPlanePartitionTower.md)
- [Exact tripling at three](../related-results/RectangularBoxesAt3.md) · [Every rectangular box](../related-results/RectangularBoxFourthPower.md) · [Fourth-power audit](../related-results/RectangularBoxAudit.md)
- [Higher cancellations between regions](../related-results/BoxTriplingComparisons.md) · [Menger deletion](../related-results/MengerTripling.md) · [Ternary masks](../related-results/TernaryMasks.md)

### From a valuation to a level polynomial

Fix the prime and the shape. A prepared polynomial controls the valuation across levels. Its variable tracks scale, whereas the variable of a local determinant records iterates.

- [Exact valuations](../related-results/RectangularBoxValuations.md) · [Valuation audit](../related-results/RectangularBoxValuationAudit.md) · [Level law](../related-results/RectangularBoxLevelLaw.md) · [Level audit](../related-results/RectangularBoxLevelAudit.md)
- [Coefficients and content](../related-results/RectangularBoxCoefficients.md) · [Conditional rational obstruction](../related-results/RectangularBoxRationalObstruction.md) · [Coefficient audit](../related-results/RectangularBoxCoefficientAudit.md)

### Can one recover a coefficient?

A formula as the sides vary, a formula at one box and an approximation to a given precision have different quantifiers. The perturbations show why a finite table alone cannot settle the fixed-value question.

- [Elementary functions of the sides](../related-results/RectangularBoxElementaryBarrier.md) · [Function audit](../related-results/RectangularBoxElementaryAudit.md) · [Independence of coefficient functions](../related-results/RectangularBoxIndividualFunctions.md)
- [Fixed values](../related-results/RectangularBoxFixedValues.md) · [Fixed-value audit](../related-results/RectangularBoxFixedAudit.md) · [Conditional rank criterion](../related-results/RectangularBoxCoefficientRank.md)
- [Elementary approximations](../related-results/RectangularBoxElementaryValues.md) · [Perturbations](../related-results/RectangularBoxPerturbation.md) · [Expression audit](../related-results/RectangularBoxExpressionAudit.md)

### Rational shifts and exceptional boxes

These arguments exploit the MacMahon recurrence beyond the ghost sequence. Follow a proposed rational root through shifts, then distinguish the size of the exceptional set from the fate of one box.

- [The exact recurrence](../related-results/RectangularBoxMacMahonRecurrence.md) · [Recurrence audit](../related-results/RectangularBoxRecurrenceAudit.md) · [Full rational shift](../related-results/RectangularBoxFullShift.md) · [Shift audit](../related-results/RectangularBoxFullShiftAudit.md)
- [Rational dilations](../related-results/RectangularBoxRationalDilations.md) · [Bounded denominators](../related-results/RectangularBoxBoundedDenominators.md) · [Translated zeros](../related-results/RectangularBoxRootTranslates.md) · [Rational critical points](../related-results/RectangularBoxRationalDerivatives.md)
- [Roots on lines](../related-results/RectangularBoxRootLines.md) · [Roots on curves](../related-results/RectangularBoxRootCurves.md) · [Directions at infinity](../related-results/RectangularBoxReductionAtInfinity.md)
- [Short expressions](../related-results/RectangularBoxSparseExpressions.md) · [Exceptional pairs](../related-results/RectangularBoxExceptionalPairs.md) · [Exceptions audit](../related-results/RectangularBoxExceptionsAudit.md)

## Sequences and coefficients

### Where do extra powers come from?

For A183068, start with the [termwise proof](../PROOF.md). The notes below develop carry bounds, scaling and cancellations that must be established before one can assign a stronger divisibility law to the Euler exponents.

- [Landau depth](../related-results/LandauDepthSupercongruenceSynthesis.md) · [Balanced factorial ratios](../related-results/BalancedFactorialRatioCubicTowers.md) · [Rational gamma ratios](../related-results/RationalGammaRatioCubicTowers.md)
- [Odd unit blocks](../related-results/OddUnitBlockFrobeniusTowers.md) · [Binomial quotient cancellation](../related-results/BinomialQuotientCancellation.md) · [Dixon and Legendre half-binomial sums](../related-results/DixonLegendreHalfBinomialTowers.md)
- [A112028 shifted binomials](../related-results/A112028EnhancedTower.md) · [A219562 shifted binomials](../related-results/A219562EnhancedTower.md) · [A288470 at odd primes](../related-results/A288470OddPrimeTower.md)
- [A365029 first lifts](../related-results/A365029FirstTwoLevels.md) · [A365029 digit reduction](../related-results/A365029AllLevelDigitReduction.md) · [A260667 prime case](../related-results/A260667PrimeBoundary.md)
- [A375178 odd powers](../related-results/A375178EnhancedOddPowerTower.md) · [A375179 and A375180 signed powers](../related-results/A375179A375180SignedOddPowerTowers.md) · [A132303 trinomial cubes](../related-results/A132303TrinomialCubeTower.md)

### Integrality before ghost coordinates

An integral sequence need not have integral Euler exponents. In these factorial-ratio families, first identify which denominators are allowed and which primes the tower covers.

- [Sporadic Bober ratios](../related-results/BoberSporadicFactorialRatioPacket.md) · [Half-index integrality](../related-results/BoberHalfIndexIntegralityTheorem.md) · [Denominators three and four](../related-results/BoberDenominatorBoundaryTheorem.md)
- [A364173 half-binomial sums](../related-results/A364173IntegralHalfBinomialTower.md) · [A364176 affine bounds](../related-results/A364176AffineLandauTower.md) · [A364183 affine bounds](../related-results/A364183AffineLandauTower.md)

### Apéry numbers and companions

These notes compare normalized defects across related sequences. A relation between first defects does not determine every higher ghost. The status index separates the original reductions from later proofs.

- [Rank-one defect relations](../related-results/AperyRankOneDefectPacket.md) · [Odd moments](../related-results/AperyOddMomentPrimeClassification.md) · [A212334 prime level](../related-results/A212334EnhancedPrimeCongruence.md)
- [A376 companion reduction](../related-results/A376AperyCompanionReduction.md) · [A376458 prime powers](../related-results/A376458EnhancedTower.md) · [A376466 ordinary indices](../related-results/A376466OrdinaryTower.md)
- [Multivariate boundary at five](../related-results/StraubPrimeFiveCoefficientPacket.md) · [A108628 half-index case](../related-results/A108628HalfIndexBoundary.md) · [Franel companions](../related-results/FranelCompanionConstantTermReduction.md)

### Coefficient extraction and reversion

Extracting one coefficient of a varying power can produce an ordinary Gauss tower. Check the index and the slope before applying an eñe product to two such towers.

- [Integral roots and the Gauss baseline](../related-results/CoefficientPowerGaussBaseline.md) · [A229452 coefficient root](../related-results/A229452CoefficientRootBaseline.md) · [A079489 Lagrange kernel](../related-results/A079489LagrangeKernelReduction.md)
- [A263843 reversion](../related-results/A263843ReversionCoefficientReduction.md) · [A245926 algebraic identity](../related-results/A245926AlgebraicCoefficientTower.md) · [A333473 algebraic family](../related-results/A333473AlgebraicFamilyTower.md)
- [Two-parameter framing](../related-results/CoefficientFramingCubicTower.md) · [Rational-framing counterexample](../related-results/RationalFramingCounterexample.md) · [Index-dependent companions](../related-results/IndexDependentCompanionPrimeBoundary.md)
- [Rays and Chebyshev coefficients](../related-results/BalaAugustCoefficientPacket.md) · [Mixed binomials](../related-results/BalaAugustMixedBinomialFollowOn.md) · [A246437 mixed steps](../related-results/MixedStepCoefficientQuadraticTower.md)
- [A124435 matrix coefficients](../related-results/BalancedMatrixCoefficientQuadraticTower.md) · [A005725 quadrinomials](../related-results/QuadrinomialCoefficientOddPrimeTower.md) · [A156554 Legendre coefficients](../related-results/A156554LegendreCoefficientTower.md)
- [Meander rows](../related-results/MeanderAdjacentBinomialTowers.md) · [Catalan ballot audit](../related-results/CatalanBallotPowerSupercongruenceAudit.md) · [Catalan and Schröder truncations](../related-results/TaylorTruncationCoefficientReduction.md)

### Cartier operators and Euler products

A Cartier operator selects coefficients along an arithmetic progression. In particular, taking coefficients of an Euler product and taking its logarithmic derivative yield different sequences. Identify which sequence carries the congruence.

- [Exponential coefficients](../related-results/ExponentialCoefficientCartierReduction.md) · [Cubic Cartier moments](../related-results/EulerProductCubicCartierMoments.md) · [Colored Euler products](../related-results/EulerProductGaussianTower.md) · [Gaussian local cases](../related-results/EulerProductGaussianLocalTable.md)
- [Negative-binomial prefixes](../related-results/MixedNegativeBinomialCubicTower.md) · [The boundary at three](../related-results/PrimeThreeNegativeBinomialBoundary.md) · [First defect](../related-results/BalaAugustFirstDefectKernel.md) · [Higher lift](../related-results/BalaAugustHigherDefectLift.md)
- [A331562 rational diagonal](../related-results/A331562UniformRationalDiagonal.md) · [Modular product coefficients](../related-results/ModularProductPrimeCoefficientPacket.md)

### Periods and limits

A quotient of constant terms may behave like a Frobenius eigenvalue under additional hypotheses. These notes test those hypotheses and distinguish convergence on a prime-power subsequence from global interpolation.

- [Constant-term quotients](../related-results/FrobeniusQuotientConstantTerms.md) · [Dwork periods](../related-results/BhattSinghDworkPeriodSupercongruence.md) · [Newton polytope cutoff](../related-results/EhrhartNewtonPrimeCutoff.md)
- [A244973 obstruction](../related-results/A244973QuadraticFrobeniusReduction.md) · [Cooper at level eleven](../related-results/CooperLevel11RarePrimes.md) · [Eta at three](../related-results/EtaPrime3CubicExtension.md) · [Binary reduction for s₁₈](../related-results/S18TwoAdicReduction.md)
- [Local convergence and interpolation](../related-results/PadicArzelaAscoliSupercongruenceTowers.md)

## Local arithmetic

### Twists and cyclotomic coefficients

A Frobenius lift may act on the coefficients as well as on the index. Compare a twisted value with its correct predecessor before passing to ordinary scalar ghosts.

- [Arithmetic Frobenius framework](../related-results/ArithmeticFrobeniusPacketFramework.md) · [Gaussian generalizations](../related-results/BalaGaussianGeneralizationMap.md) · [Twist experiments](../related-results/BalaGaussianTwistPilot.md)
- [Gaussian and cyclotomic twists](../related-results/GaussianFrobeniusTwists.md) · [Binomial powers](../related-results/BinomialPowerFrobeniusTheorem.md) · [Multinomial powers](../related-results/MultinomialPowerFrobeniusTowers.md)
- [A005259 and A333592](../related-results/QuadraticGaussianQueueTheorem.md) · [A228960 and A350383](../related-results/CyclotomicCoefficientPairTheorem.md) · [Cyclotomic framings](../related-results/CyclotomicRationalFramingTower.md)
- [q-calculus and Landau depth](../related-results/QCalculusCyclotomicSupercongruences.md) · [A351858 family boundary](../related-results/A351858CyclotomicFamilyBoundary.md)

### Gaussian integers

Splitting, inertia and ramification change the local calculation. In particular, handle the prime above two separately. The canonical products here arise from Gaussian Lucas ratios.

- [Gaussian Lucas literature](../related-results/GaussianLucasLiteraturePuzzle.md) · [Scaling experiments](../related-results/GaussianLucasScalingExperiment.md) · [Prime-power congruence](../related-results/GaussianLucasPrimePowerTheorem.md)
- [Ramification experiment](../related-results/GaussianLucasRamifiedTwoExperiment.md) · [Ramified proof](../related-results/GaussianLucasRamifiedTwoTheorem.md) · [Canonical products](../related-results/GaussianLucasCanonicalProducts.md)
- [Critical shells](../related-results/GaussianCriticalShellFiltration.md) · [Return dynamics](../related-results/GaussianProductDynamicsConjectures.md) · [Chowla–Dwork–Evans defect](../related-results/ChowlaDworkEvansSplitDefect.md)
- [Power sums](../related-results/GaussianPowerSumConjectures.md) · [Wolstenholme sums](../related-results/GaussianWolstenholmeCitationNetwork.md) · [Citation boundaries](../related-results/GaussianCitationNetworkBoundaryReport.md)

### Local Galois groups at two

Counting lifts or surjections with a given target retains group structure. A list of scalar traces alone cannot specify the choices in these counting problems.

- [Manuscript audit](../related-results/GQ2CurrentPdfAudit.md) · [Orientation lifts](../related-results/GQ2OrientationLifts.md) · [Extraspecial obstruction](../related-results/GQ2ExtraspecialObstruction.md)
- [Abelian targets](../related-results/GQ2FiniteAbelianCounts.md) · [Dihedral targets](../related-results/GQ2DihedralCounts.md) · [Quaternion targets](../related-results/GQ2QuaternionCounts.md) · [Semidihedral and modular targets](../related-results/GQ2MaximalCyclicCounts.md)

### Dyadic actions and observables

The acting maps here are affine transformations and Dehn twists. Compare what a conjugacy statistic sees with what is required to reconstruct an action. There is no assumed identification with a shtuka.

- [Mixed cohomology](../related-results/DyadicAffineMixedCohomology.md) · [Words and almost periodicity](../related-results/DyadicTwistGrammarAlmostPeriodicity.md) · [Conjugacy moments](../related-results/DyadicDehnTwistConjugacyMoments.md)
- [Exact sampling](../related-results/DyadicDehnTwistSampler.md) · [Fixed-generator walk](../related-results/DyadicDehnTwistCayleyWalk.md)

## Other questions

### Walsh spectra

The Euler-product defect leads to functions on the binary cube. A Walsh degree describes a subset of coordinates. It plays a different role from the power in a trace.

- [Hypercube defect](../related-results/DyadicHypercubeDefect.md) · [Walsh coefficients](../related-results/DyadicHypercubeWalshAnalysis.md) · [Joint spectra](../related-results/DyadicHypercubeJointSpectrum.md) · [Planar noise](../related-results/BlackNoiseWalshCongruences.md)

### Matrix inequalities

Tensor calculations can test a matrix inequality independently of all Frobenius or orbit interpretations.

- [Four-matrix counterexample](../related-results/ZhangFourMatrixCounterexample.md)

### Independent archive

The following notes stand outside the comparison.

- [Cryptography connections](../related-results/CryptographyConnections.md) · [Affine spectra](../related-results/AffineSpectrumHashing.md) · [Matroid law](../related-results/MatroidHashingLaw.md) · [Priority audit](../related-results/HypercubeHashingPriorityAudit.md)

## Research history

### Which question came from which source?

Start here to check the wording of a conjecture or to trace a change in its status. The research ledgers record earlier decisions. The comparison adds no new status to those entries.

- [Literature census](../related-results/SupercongruenceLiteratureCensus.md) · [OEIS queue](../related-results/BalaOeisSupercongruenceQueue.md) · [The 110 records](../related-results/Bala110ProofCampaign.md) · [Source boundaries](../related-results/Bala110LiveSourceBoundary.md) · [Remaining targets](../related-results/Bala110RemainingOpenTargets.md)
- [July update](../related-results/BalaJuly31ResearchUpdate.md) · [August correspondence draft](../related-results/BalaBoberAugustReply.md) · [Lean transfer ledger](../related-results/OpenAITenAdvancesTransferLedger.md)

Check the coverage of this guide with `python3 verification/check_system_map.py` from the repository root.
