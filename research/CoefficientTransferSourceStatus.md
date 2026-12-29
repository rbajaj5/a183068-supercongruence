# Coefficient-transfer source status

**Checked:** 2026-12-01, America/New_York (2026-12-02 UTC).

**Statement and status:** the exact registered A113424, A229452, and A362733 targets have merged upstream proofs with successful recorded kernel/axiom checks. A008978 has a separate open submission. The signed A113424 deductions and generic multinomial transfer integrated here are audited handwritten drafts, not new formally accepted targets.

**Source/priority boundary:** this is a bounded source-status reconciliation, not specialist peer review or a literature-priority determination. It replaces stale open-target descriptions while preserving the earlier baseline arguments. No new Lean proof or local Lean build was run.

## 1. Pinned targets and recorded acceptance

The live PR states and source heads below agree with the supplied archive's preparation manifest. Each inspected proof closes `OMA.solution` with the exact corresponding `OMA.S_oeis_….main` type. The registered statement files are specification files with placeholders; acceptance concerns the submitted proof and its checked target.

| Target | PR state at this check | Proof source head | Recorded checks |
|---|---|---|---|
| A113424 | [#122694](https://github.com/lefttosolve2/open-math-agents/pull/122694), merged 2026-12-01 | `51d27521bec73ac151ad751bf18e9eb09167940c` | [Job 141522561116](https://github.com/lefttosolve2/open-math-agents/actions/runs/46319021077/job/141522561116): lint, compilation/axiom audit, and acceptance gate succeeded |
| A229452 | [#71613](https://github.com/lefttosolve2/open-math-agents/pull/71613), merged 2026-11-29 | `e57ef0b0af0b418a2f67bbae0007cb91142af118` | [Job 141269209984](https://github.com/lefttosolve2/open-math-agents/actions/runs/46238311086/job/141269209984): lint, compilation/axiom audit, and acceptance gate succeeded |
| A362733 | [#54936](https://github.com/lefttosolve2/open-math-agents/pull/54936), merged 2026-11-28 in America/New_York (2026-11-29 UTC) | `093de7249f1178db6947939f1bce2b1d7de74a57` | [Job 141200862611](https://github.com/lefttosolve2/open-math-agents/actions/runs/46216230914/job/141200862611): lint, compilation/axiom audit, and acceptance gate succeeded |
| A008978 | [#108457](https://github.com/lefttosolve2/open-math-agents/pull/108457), open | `434323e0942e72583a73111305c84e09016b7ad2` | Author reports local Lean 4.33.1 acceptance and linter success; no PR-triggered Actions runs or combined status entries were returned for this head |

The three successful job logs report kernel acceptance with axioms confined to `propext`, `Classical.choice`, and `Quot.sound`. These are observed upstream checks, not local reruns. Their merge commits are respectively:

- A113424: `8e0e4d62a30e58aae426f6574d67e96abbdd5ac2`.
- A229452: `ae88bef4dafd5b60bbd0bfc26fbbec7810f6fe6d`.
- A362733: `093afa48a880e3f4c241bf367be97d41a5df4372`.

A008978 has no observed merge. An API-generated test-merge SHA for an open PR is not evidence of acceptance or merging. Formal acceptance is also distinct from journal publication and conventional specialist review.

## 2. Exact scope of each registered target

### A113424: positive exponent slopes

The [registered statement](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/statements/oeis-a113424.lean) uses
\[
A(n)=\frac{(6n)!}{(3n)!(2n)!n!},\qquad
F(0)=1,\qquad [x^n]F^{60n}=A(n).
\]
It proves integral coefficients of \(F\) and
\[
[x^{np^j}]F^{knp^j}-[x^{np^{j-1}}]F^{knp^{j-1}}
\in p^{3j}\mathbb Z
\]
for prime \(p\ge7\) and positive integers \(k,n,j\). There is no coprimality condition on \(n\) or \(k\).

The registered theorem alone does not state the signed, zero-slope, normalized, or logarithmic extensions. Their [handwritten note](../related-results/A113424SignedStrengthening.md) uses additional information in the [accepted proof body](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/proofs/oeis-a113424.lean): `OMA.A113424.solution_of_arithmetic` retains the exponent factor in both branches, with witnesses `60 * zM * z` and `(r : ℤ) * z`. The arithmetic and partition hypotheses used there are discharged in the source.

Formal differentiation gives
\[
Q_N(k)=[x^N]F^{kN}=kU_N(k),\qquad
U_N(k)=[x^{N-1}]F'F^{kN-1}\in\mathbb Z.
\]
The note then uses exact cancellation and finite differences to extend the normalized bound to all integer \(k\), including zero. Its p-adic interpolation and cubic Möbius/trilogarithm consequences remain separately labelled handwritten deductions. No new compilation is claimed for these extensions.

### A229452: equal-part exponential input

For \(m\ge1\), the [registered statement](https://github.com/lefttosolve2/open-math-agents/blob/e57ef0b0af0b418a2f67bbae0007cb91142af118/statements/oeis-a229452.lean) characterizes
\[
E_m(x)=\exp\!\left(\sum_{n\ge1}
\frac{(mn)!}{m!(n!)^m}\frac{x^n}{n}\right).
\]
For every such \(m\), it proves integrality and cubic adjacent congruences for \([x^n]E_m^n\) at every prime \(p\ge5\), with positive index and level parameters. For \(m=3\), its final conjunct additionally proves the congruence for \([x^{rn}]E_m^{sn}\), for every positive integer \(r\) and signed integer \(s\).

The [proof source](https://github.com/lefttosolve2/open-math-agents/blob/e57ef0b0af0b418a2f67bbae0007cb91142af118/proofs/oeis-a229452.lean#L2634) contains the stronger private lemma `OMA_A229452.bb_supercong_ge2`: the latter all-slope congruence holds for every \(m\ge2\), not only \(m=3\). This is an inspected internal theorem in the accepted file; it is not the wording of the registered final conjunct or a public import API. Equal-part specializations must be compared with this stronger scope before being counted as new applications or solves. Any further passage from this exponential family to a coefficient root must state its own transfer identity.

### A362733: second transform, all odd primes

The [registered statement](https://github.com/lefttosolve2/open-math-agents/blob/093de7249f1178db6947939f1bce2b1d7de74a57/statements/oeis-a362733.lean) starts from \(a_0(n)=(3n)!/(n!)^3\), forms
\[
E(x)=\exp\!\left(\sum_{n\ge1}a_0(n)x^n/n\right),\quad
a_1(n)=[x^n]E^n,
\]
then forms \(F(x)=\exp(\sum_{n\ge1}a_1(n)x^n/n)\) and \(a_2(n)=[x^n]F^n\).
It proves
\[
a_2(np^j)-a_2(np^{j-1})\in p^{3j}\mathbb Z
\]
for every prime \(p\ge3\) and positive integers \(n,j\), including the previously outstanding prime \(3\).

The [source theorem](https://github.com/lefttosolve2/open-math-agents/blob/093de7249f1178db6947939f1bce2b1d7de74a57/proofs/oeis-a362733.lean#L3853) `DeBruijnTernary.literalIterate_integer_tower_odd_prime` covers every positive iterate. The registered target is the second iterate. The source credits Blanco Gómez for the earlier \(p\ge5\) cases; this reconciliation does not independently assess that paper's publication or priority status.

The historical repository formula \(a_2(N)=\tfrac12[x^N]E^{2N}\) is matched
to this registered iterate by the explicit formal Lagrange-inversion argument
in [the dated update to Section 5](../related-results/ExponentialCoefficientCartierReduction.md#5-a362733).

### A008978: open submission with a distinct normalized small-prime case

The [registered statement](https://github.com/lefttosolve2/open-math-agents/blob/434323e0942e72583a73111305c84e09016b7ad2/statements/oeis-a008978.lean) uses \(A(n)=(5n)!/(n!)^5\),
\[
E(x)=\exp\!\left(\sum_{n\ge1}\frac{A(n)}{120n}x^n\right),
\qquad [x^n]F^{120n}=A(n),\qquad E(0)=F(0)=1.
\]
Its conjunction asserts integrality of both series and cubic congruences for \([x^n]E^{rn}\) and \([x^n]F^{rn}\), for positive integer \(r\), prime \(p\ge5\), and positive indices and levels. The [submitted proof](https://github.com/lefttosolve2/open-math-agents/blob/434323e0942e72583a73111305c84e09016b7ad2/proofs/oeis-a008978.lean) targets this exact conjunction. It remains an open submission at this check, with author-reported local validation.

Its treatment of \(p=5\) with normalization \(c=120\) is more specialized than the generic draft's condition \(p\nmid c\). The generic draft cannot be used to claim this particular normalized \(p=5\) case automatically.

## 3. Scope of the integrated written extensions

The [generic multinomial draft](../related-results/GenericMultinomialCoefficientTransfer.md) takes positive integers \(d_1,\ldots,d_r,c,K,N\), with \(D=\sum_i d_i\) and
\[
A(n)=\frac{(Dn)!}{\prod_i(d_i n)!}.
\]
It assumes \(B=A/c\) is integral and satisfies Gauss congruences at every prime. These global premises construct the integral root \(F\in1+x\mathbb Z[[x]]\) satisfying \([x^n]F^{cn}=A(n)\).

For a prime \(p\ge5\), \(p\nmid c\), at least three \(p\)-unit weights, \(p\mid N\), and nonzero signed integer \(R\), the written result is
\[
v_p\!\left([x^{KN}]F^{RN}
-[x^{KN/p}]F^{RN/p}\right)\ge3v_p(N)+v_p(R).
\]
The \(R=0\) difference is zero, and \(v_p(0)=+\infty\). For arbitrary \(K\), this is a local bound; it does not establish global divisibility by the full integer \(R\). The A113424 degree-one identity above supplies that global exponent factor in its separate setting.

For \(c=1\), the written cyclic-word argument discharges both global premises. Arbitrary normalization does not: the exact warning example with weights \((1,3,3)\), \(c=140\), gives \(F_2=804/5\).

The [exact-text audit](MathematicalAudit.md) identified no gap in the two supplied handwritten proofs under their stated hypotheses. Its two SHA-256 digests identify the reviewed bytes; this source-status note does not replace that audit. Historical formalization suggestions inside those reviewed files are retained as historical text. The current handoff defers their execution.

The small-prime losses at \(2,3,5\) remain computational candidates, separate from the completed written arguments and exact counterexamples. The Newton-interior count is an elementary written argument; the sampled Dwork-matrix ranks are finite evidence, not generic-rank or cohomological theorems.

## 4. Attribution and remaining limits

The original A183068 proof-draft attribution to Ravi Bajaj and Alexander Burns is retained. It does not imply that Burns reviewed or coauthored every later note.

The accepted A113424 submission is by GitHub user `KeyJayY`. Its proof and PR credit Peter Bala for the conjecture, Ravi Bajaj for the earlier coefficient-power Gauss/integrality baseline, Fran Suškovic Stipanovic for the A008978 coefficient-framing argument and formalization, and Seiichi Manyama for the formal Lagrange–Bürmann lemmas. The A008978 PR identifies Fran Suškovic Stipanovic as its submitter. The A229452 proof credits Daniel Whorlow (`draonbioetl`); the A362733 PR was submitted by `sarveshkapre`. The registered statement files credit Sudharsan Rajendiran.

The new notes record their mathematical contributions explicitly: extraction of source witnesses followed by differentiation and finite differences for the signed strengthening; a general residue estimate, complete coarse-factor comparison, and signed Lagrange transfer for the generic family. Their supplied review record is independent AI-assisted review. Codex performed this integration's source reconciliation at Ravi Bajaj's request; this is not evidence of additional specialist review or another person's endorsement.

No literature-wide novelty conclusion follows from this audit. The three merged named targets may be classified as external formal acceptance, while the new handwritten claims retain their actual review stage and structural-follow-on source status.
