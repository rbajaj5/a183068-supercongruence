# What the repository actually uses: p-adic geometry and RH

**Scope.** This is a bounded dependency audit of
[rbajaj5/a183068-supercongruence at e6955c6a329a713e7ed7b3f1dca165f587131c90](https://github.com/rbajaj5/a183068-supercongruence/tree/e6955c6a329a713e7ed7b3f1dca165f587131c90),
not a literature-wide priority assessment. The recursive tree, main indexes,
relevant complete notes, and repository searches for “Bhatt”, “prismatic”,
“Mathew”, “Alpoge”, “GRH”, and “Riemann” were inspected. Search absence is
limited evidence; it does not certify every historical branch or unindexed
attachment.

## 1. Demonstrated dependencies versus interpretation

| Repository source | What it actually establishes | Role of the advanced theory |
| --- | --- | --- |
| [Bhatt–Singh/Dwork period synthesis][bs-note] | For \(A_d(n)=(dn)!/(n!)^d\), an adjacent-scale valuation bound with a digit-sum bonus \(s_p(n)v_p(d!)\). | Bhatt–Singh supplies the geometric context. The displayed congruence proof uses classical relative multinomial scaling and Legendre’s formula. |
| [q-calculus and cyclotomic congruences, §7][q-note] | Polynomial congruences modulo powers of cyclotomic polynomials, with an explicit corrected cubic defect. | The identification \([p]_q=\Phi_p(q)\) relates the ideal to the q-crystalline prism. The note explicitly says no prismatic object has been attached to its sums. |
| [Crystalline-locus support bridge][crys-note] | Nested locally finite Frobenius supports yield ordinary Gauss congruences and an exact higher-divisibility criterion. | The imported geometric input is Kansal–Levin–Savitt’s inclusion classification, not a Bhatt theorem. Stronger divisibility remains an additional arithmetic task. |
| [Arithmetic Frobenius packet framework][packet-note] | Local assembly, integral closure operations, orbit counting, and valuation budgets. | Frobenius compatibility is specified as a hypothesis to prove for each family; naming a packet does not provide its precision. |
| [Frobenius quotients and constant terms][fq-note] | An exact first-defect formula and counterexamples to overly strong Dwork inferences. | Standard Dwork hypotheses neither supply every desired scalar pairing nor automatically apply to the repository’s particular Laurent polynomials. |

The first row’s arithmetic theorem is independent of the geometric motivation:
\[
v_p(A_d(np^r)-A_d(np^{r-1}))
\ge 3(r+v_p(n))-\epsilon_p+s_p(n)v_p(d!),
\]
where \(\epsilon_2=2,\epsilon_3=1,\epsilon_p=0\) for \(p\ge5\).
This is the repository’s claim and proof structure, not a claim that
Bhatt–Singh proved that congruence.

## 2. What the primary Bhatt results say

[Bhatt–Singh, Theorem 4.1][bs-primary] concerns a homogeneous degree-\(n+1\)
polynomial in \(n+1\) variables with Jacobian ideal primary to the homogeneous
maximal ideal. In particular, under \(p\ge n-1\), its threshold sequence has
\(G_f(z)=(1-hz)/(1-pz)\) and \(\operatorname{fpt}(f)=1-h/p\).
The identification of \(h\) with Hasse-invariant vanishing requires the
paper’s further prime bound. Those hypotheses should accompany any reuse;
the short repository introduction suppresses some of them.

[Bhatt–Scholze, Theorem 1.8][prisms-primary] constructs Frobenius-equipped
prismatic cohomology for smooth formal schemes over bounded prisms and gives
comparison theorems, including crystalline comparison. Example 1.3(4)
describes the q-crystalline prism. These results provide a cohomological
framework; they do not state a \(p^{3r}\) estimate for arbitrary factorial
ratios or coefficient roots.

The inspected [Jacobian finite-field note, §7][mathew-note] mentions
**Akhil Mathew as provenance for an input example**, rather than importing
a theorem of Mathew into the supercongruence proof. No Alpoge match appeared
in this repository search. Thus there is presently no documented basis here
for calling the coefficient-transfer theorem an Alpoge–Mathew application.
Names and relevant ideas should be credited at the specific role actually
supported by a source.

## 3. The missing bridge is a quantitative theorem

To turn prismatic machinery into a proof of a particular cubic tower, an
application needs four concrete ingredients.

1. **Realization.** Exhibit the exact sequence as a period, coefficient,
   trace, or integral functional on a specified cohomological object.
   Match all normalizations, coefficient roots, twists, and index slopes.
2. **Integral control.** Specify the prism, model, good-prime conditions,
   integral lattice, and relevant Frobenius-stable component. Prove that
   comparison and extraction preserve the required integral lattice;
   rational comparison alone can lose powers of \(p\).
3. **Cubic precision.** Prove that the actual adjacent-level defect is in
   \(p^{3r}M\), or prove the corresponding matrix estimate before applying
   an integral functional. Frobenius existence, ordinarity, or a slope
   description alone is not this estimate. Any gain from filtration,
   symmetry, or cancellation must be quantified uniformly in \(r\).
4. **Transfer.** Show that the functional commutes with the chosen
   transition, account for denominators, and handle exceptional primes.
   A theorem for the underlying period does not automatically survive
   coefficient-root framing.

The support-count version is particularly explicit. If
\(a_n=\sum_{d\mid n}d\,b_d\) counts Frobenius orbits, the support bridge proves
that cubic towers are equivalent to
\[
\ell^{2r}\mid b_{m\ell^r}\qquad(\ell\nmid m).
\]
Support inclusion supplies the baseline, not this extra multiplicity.

Our [Newton-interior boundary note](../related-results/MultinomialNewtonInteriorBoundary.md)
adds a concrete obstacle for the natural multinomial model: weights
\((1,2,3)\) give ten interior lattice points. A singleton-interior scalar
criterion therefore cannot simply be applied to that realization. An
alternative realization or an invariant scalar component remains possible.

## 4. RH and GRH are a separate dependency question

The repository’s [Gaussian literature map, §3.5][jerby-note] uses Jerby’s
finite-dimensional parameter-family strategy as motivation, then proves its
local isometry statement by logarithmic-moment estimates. It explicitly
separates that arithmetic construction from Dyson Brownian motion. This is
not a dependency of the arithmetic proof on the claimed pair-correlation
result or on RH.

None of the coefficient-transfer, multinomial-scaling, or support-count
arguments audited here assumes RH or GRH. A new theorem about classical
zeta or \(L\)-functions would become relevant only through a stated bridge,
for example a prime-distribution estimate required by a different algorithm.
It does not itself strengthen a local congruence from \(p^r\) to \(p^{3r}\).
Likewise, finite-field Frobenius terminology should not be conflated with
classical RH/GRH. Current proof-status assessments belong in a separately
dated source audit; they cannot replace the missing local divisibility
argument.

[bs-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/BhattSinghDworkPeriodSupercongruence.md
[q-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/QCalculusCyclotomicSupercongruences.md
[crys-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/CrystallineLocusSupportFrobeniusBridge.md
[packet-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/ArithmeticFrobeniusPacketFramework.md
[fq-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/FrobeniusQuotientConstantTerms.md
[bs-primary]: https://arxiv.org/html/1307.1171v2
[prisms-primary]: https://arxiv.org/pdf/1905.08229
[mathew-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/JacobianCounterexampleFiniteFieldCounts.md
[jerby-note]: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/GaussianLucasLiteraturePuzzle.md
