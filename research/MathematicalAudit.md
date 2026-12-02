# Mathematical audit of the coefficient-transfer upgrade

Audit date: 2026-12-02.

**Review type:** independent AI-assisted mathematical and source review. This record is not a Lean certificate, a literature-priority determination, or human peer review. No remote repository changes were made by this reviewer.

## Exact reviewed texts

The following SHA-256 digests identify the reviewed UTF-8 files byte for byte. Any later edit requires a new digest and, if mathematical content changes, a new review.

| Repository path | Bytes | SHA-256 |
|---|---:|---|
| `related-results/GenericMultinomialCoefficientTransfer.md` | 20591 | `7eb98848bcf46c7d93e0056acd299b512bd9cd01ffa6b8f64314060a97ec5320` |
| `related-results/A113424SignedStrengthening.md` | 17565 | `61ef206e7ef8cb82a60b01007262413c7b0903e52f5eb1fb04e4bd1ef997ffd7` |

## Generic multinomial theorem

**Conclusion of review:** no gap was identified in the complete handwritten proof under its stated hypotheses.

For positive weights `d_i`, total `D=sum d_i`, and `A(n)=(Dn)!/prod((d_i n)!)`, the normalized theorem assumes both global integrality of `B=A/c` and the all-prime Gauss congruences for `B`. Its good-prime conditions are `p>=5`, `p` not dividing `c`, and at least three denominator weights not divisible by `p`.

The reviewed result permits every positive degree slope `K`, every signed exponent slope `R`, and every positive `N` divisible by `p`. For the coefficient root defined by `[x^n]F^(c n)=A(n)`, it proves the local bound

\[
v_p\left([x^{KN}]F^{RN}-[x^{K N/p}]F^{R N/p}\right)
\ge 3v_p(N)+v_p(R)
\]

when `R` is nonzero; the `R=0` difference is zero.

The independent review checked:

1. **Global series integrality.** The Möbius/Euler-product proof uses the full all-prime Gauss premise; index dilation preserves that premise. This supplies the integral coarse exponential factors, including negative integer powers.
2. **Relative factorial scaling.** The inverse-square sum modulo `q` and inverse sum modulo `q^2` prove the shifted unit-block congruence modulo `q^3`; factorial splitting and balance then give the relative multinomial ratio. All denominators used in the modular step are p-units.
3. **Residue-row estimate.** For positive residues whose sum is integral, the fractional-part sums are integers. Each p-unit weight contributes at least one, yielding the stated `max(C,u+1)` bound.
4. **Multiplicity denominators.** The sum of valuations of all multiplicity factorials is included. The terminal row and the bound `(p-1)L<=C` absorb the entire denominator loss.
5. **Fine terms and relative comparisons.** Positivity of the factorial-ratio sequence ensures that the term ratios exist. The minimum part valuation divides the argument into a vanishing lower term and a relative-cubic comparison.
6. **Coarse comparison and convolution.** Its logarithmic difference has the claimed valuation after the coefficient-index denominator is subtracted. Exponentiation preserves that bound. Support on multiples of `q` ensures that convolution uses only the fine coefficients whose integrality and difference bounds were proved.
7. **Signed Lagrange transfer.** The identity with `R-cK` is exact over the rationals before any valuation inference. Cancelling this factor loses no precision because the companion bound retains the same factor. No p-unit condition on `K`, `R`, or `R-cK` is used.
8. **Exceptional slope.** `R=cK` reduces to the adjacent difference of `A(KN)`. Relative scaling at `v_p(KN)` is sufficient for the asserted bound, using `p` not dividing `c`.
9. **Unnormalized case.** For `c=1`, primitive zero-exponent word orbits give all-prime Gauss congruences. Thus this corollary discharges the two normalization premises rather than assuming them.

The result is conditional on the two normalization premises when `c` is arbitrary. Taking `c=A(1)` is not automatically valid. The `c=1` corollary is unconditional under the stated weight and good-prime conditions.

The all-slopes result is a **local p-adic bound**. It does not assert that the full integer `R*p^(3v_p(N))` divides every difference when `K>1`. Formal differentiation gives `K*Q=R*U`, so unconditional global divisibility by `R` would require an additional argument. The theorem as reviewed makes no such claim.

## A113424 source-branch extraction

The accepted source was inspected at commit

`51d27521bec73ac151ad751bf18e9eb09167940c`:

- [Proof](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/proofs/oeis-a113424.lean).
- [Registered target](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/statements/oeis-a113424.lean).
- [Recorded successful kernel and axiom check](https://github.com/lefttosolve2/open-math-agents/actions/runs/46319021077/job/141522561116).

The accepted arithmetic and partition inputs are proved in the source. The final `OMA.solution` has the exact registered type and no leftover arithmetic hypotheses. The submitted proof file contains no `sorry`, `admit`, added `axiom`, or `native_decide` occurrence; the recorded kernel audit permits only `propext`, `Classical.choice`, and `Quot.sound`. This audit did not rerun Lean locally.

The stronger handwritten extraction relies on the body of `OMA.A113424.solution_of_arithmetic`:

- For positive `k!=60`, `PowerSeries.bala_inversion_transfer` gives `(k-60)*Delta_F=k*Delta_E`. `A113424.h2_from_fine` gives `d*Delta_E=p^(3j)*(k-60)*z` with `p` not dividing `d`. Exact cancellation gives `d*Delta_F=p^(3j)*k*z`, even if `p` divides `k-60`.
- For `k=60`, the relative factorial-ratio branch uses the explicit integer witness `60*zM*z`, where `zM=B(M)` is integral. Thus this branch retains the same exponent factor as well.
- The generic identity `Q_N(k)=k*[x^(N-1)]F'F^(kN-1)` makes the normalized quotient an integer. It justifies clearing the p-unit denominator after division by nonzero `k`, including `p|k`.
- The normalized difference is a rational polynomial in `k`. Newton finite differences extend the positive-integer divisibility to all signed integers and zero. Its zero value is the logarithmic-derivative sequence, not a division by zero.
- Fixed-prime p-adic interpolation uses continuity and closedness. The global cubic Möbius localization uses integer `k` and cancellation at every prime at least seven. These are distinct statements and are explicitly separated in the reviewed note.

The `p=5` counterexample was independently recomputed by recursively enforcing `[x^n]F^(60n)=A(n)` with exact rational arithmetic through degree five. It gives `F_5=264117464`, `[x^5]F^5=1354947151`, and a difference from `[x]F` of `1354947150`, congruent to 25 modulo 125.

## Remaining gates

- The generic theorem and extracted corollaries are complete handwritten proofs, not newly compiled Lean theorems.
- Any implementation must preserve the registered targets and attributions and discharge the normalization premises for each chosen normalized example.
- Independent source review has not established novelty of the generic family, signed strengthening, logarithmic sequence, p-adic interpolation, or Möbius/trilogarithm packaging.
- Finite exact computations can detect errors and document examples; they are not the justification for the universal statements.
