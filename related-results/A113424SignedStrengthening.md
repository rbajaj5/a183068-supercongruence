# A113424: normalized, signed, and logarithmic-derivative supercongruences

**Status:** complete handwritten deductions from the accepted A113424 proof, with the supporting source pinned below. These deductions have not yet received a separate Lean certificate. No priority or independent open-problem solve is claimed.

**Upstream result used:** Peter Bala's registered A113424 conjecture, proved in open-math-agents PR [#122694](https://github.com/lefttosolve2/open-math-agents/pull/122694). The accepted proof credits Fran Suškovic Stipanovic's A008978 argument and formalization, Seiichi Manyama's Lagrange inversion formalization, and, in the PR description, Ravi Bajaj's earlier coefficient-root integrality baseline. The present note extracts a factor retained in the proof's intermediate identities and then applies elementary formal differentiation and finite differences.

## 1. Pinned sources and the boundary of the deduction

All references to the accepted source below mean commit

`51d27521bec73ac151ad751bf18e9eb09167940c`.

- [Accepted Lean proof](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/proofs/oeis-a113424.lean).
- [Registered statement](https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/statements/oeis-a113424.lean).
- [Successful verification job](https://github.com/lefttosolve2/open-math-agents/actions/runs/46319021077/job/141522561116): the recorded verdict is “accepted - kernel accepted; axioms within propext, Classical.choice, Quot.sound”.
- [Earlier integrality and Gauss baseline](https://github.com/rbajaj5/a183068-supercongruence/blob/main/related-results/CoefficientPowerGaussBaseline.md).
- [OEIS A113424](https://oeis.org/A113424).

The registered conclusion has positive integer exponent parameters and modulus \(p^{3j}\). The factor in the normalized conclusion below is obtained from the **body of the accepted proof**, not by claiming that its final theorem statement alone explicitly contains it. The finite-difference argument, signed extension, and logarithmic-derivative conclusion in this note are handwritten deductions.

## 2. Definitions and nonvacuity

Put

\[
A(N)=\frac{(6N)!}{(3N)!(2N)!N!}
     =\binom{6N}{3N}\binom{3N}{N}\qquad(N\ge0).
\]

There is a unique formal series \(F\in1+x\mathbb Q[[x]]\) satisfying

\[
[x^N]F(x)^{60N}=A(N)\qquad(N\ge0). \tag{2.1}
\]

Indeed, for \(N\ge1\), writing \(F=1+\sum_{i\ge1}f_i x^i\), the left side is \(60Nf_N\) plus a polynomial in \(f_1,\ldots,f_{N-1}\). This determines \(f_N\) recursively over \(\mathbb Q\). At \(N=0\), both sides are 1. The accepted theorem establishes that this series belongs to \(1+x\mathbb Z[[x]]\).

The constant coefficient 1 implies \(F^{-1}\in\mathbb Z[[x]]\): its coefficients are obtained recursively from \(F F^{-1}=1\), using no integer division. Thus \(F^a\) is defined and integral for every \(a\in\mathbb Z\).

For \(N\ge1\) and \(k\in\mathbb Z\), define

\[
Q_N(k)=[x^N]F(x)^{kN},
\qquad
U_N(k)=[x^{N-1}]F'(x)F(x)^{kN-1}. \tag{2.2}
\]

Both values are integers. For positive \(k\), \(Q_N(k)\) is the registered coefficient-power family \(b_k(N)\). The definition of \(U_N(k)\) is meaningful at \(k=0\), without division by zero.

For a prime \(p\) and a nonzero integer \(a\), \(v_p(a)\) denotes \(v_p(|a|)\). We use \(v_p(0)=+\infty\) only in valuation consequences.

## 3. The intermediate identity retained by the accepted proof

### Lemma 3.1: a cleared congruence with the exponent factor

Let \(p\ge7\) be prime, \(n,j\ge1\), and \(k\ge1\). Set

\[
N=np^j,\qquad M=np^{j-1}.
\]

Then there exist integers \(d,z\), with \(p\nmid d\), such that

\[
d\bigl(Q_N(k)-Q_M(k)\bigr)=p^{3j}kz. \tag{3.1}
\]

**Source verification and proof.** Define \(B(0)=0\) and \(B(a)=A(a)/60\) for \(a\ge1\). The accepted lemma `OMA.A113424.arithmetic` proves that every \(B(a)\) is integral, proves the ordinary Gauss property, proves the relative cubic factorial-ratio estimate, and proves the carry estimates needed by the partition argument. Its hypotheses are discharged in that source; they are not added assumptions here.

Let

\[
E(x)=\exp\left(\sum_{a\ge1}\frac{B(a)}a x^a\right).
\]

The accepted `A113424.h2_from_fine`, supplied with the established arithmetic and partition estimates in `OMA.A113424.solution_of_arithmetic`, proves the following for every integer \(s\): there are integers \(d,z\) with \(p\nmid d\) for which

\[
d\left([x^N]E^{sN}-[x^M]E^{sM}\right)
   =p^{3j}s z. \tag{3.2}
\]

The accepted `PowerSeries.bala_inversion_transfer` gives, for every positive integer \(T\),

\[
(k-60)Q_T(k)=k[x^T]E^{(k-60)T}. \tag{3.3}
\]

If \(k\ne60\), set \(s=k-60\). Subtracting (3.3) at \(T=N,M\), multiplying by \(d\), and using (3.2) yields

\[
s\,d\bigl(Q_N(k)-Q_M(k)\bigr)=p^{3j}ksz.
\]

Cancel the nonzero rational number \(s\) to obtain (3.1). This is exact cancellation in an equality. It does not require \(p\nmid(k-60)\); no p-adic precision is lost because the right side already contains the same factor \(s\).

For \(k=60\), the accepted relative factorial-ratio estimate supplies integers \(d,z\), \(p\nmid d\), such that

\[
d\bigl(B(N)-B(M)\bigr)=p^{3j}B(M)z.
\]

By (2.1), \(Q_N(60)-Q_M(60)=60(B(N)-B(M))\). Therefore

\[
d\bigl(Q_N(60)-Q_M(60)\bigr)
   =p^{3j}\,60\,(B(M)z),
\]

which is (3.1), since \(B(M)z\) is an integer. In the Lean source, the corresponding witness in this branch is exactly `60 * zM * z`, with `zM` the integral value of \(B(M)\). In the other branch the witness is `(r : ℤ) * z`, where source variable `r` is this note's exponent parameter \(k\). This proves the extracted lemma. \(\square\)

## 4. A generic integer normalization identity

### Lemma 4.1

For every \(N\ge1\) and every \(k\in\mathbb Z\),

\[
Q_N(k)=kU_N(k). \tag{4.1}
\]

**Proof.** Formal differentiation, valid also for negative powers of a unit, gives

\[
\frac{d}{dx}F^{kN}=kN F'F^{kN-1}.
\]

Comparing coefficients of \(x^{N-1}\) gives \(NQ_N(k)=kNU_N(k)\). Cancel the positive integer \(N\) in characteristic zero. The value \(U_N(k)\) is integral by (2.2), including when \(k\) is zero or negative. \(\square\)

Consequently, for nonzero \(k\), \(Q_N(k)/k\) is an integer. The source's cleared identity can therefore be normalized in \(\mathbb Z\), even if \(p\mid k\).

## 5. Positive exponents and the stronger index precision

### Proposition 5.1

For every prime \(p\ge7\), integers \(n,j,k\ge1\), and \(t=v_p(n)\),

\[
U_{np^j}(k)-U_{np^{j-1}}(k)
   \in p^{3(j+t)}\mathbb Z. \tag{5.1}
\]

**Proof.** First apply Lemma 3.1 and substitute Lemma 4.1. Cancelling the nonzero integer \(k\) gives

\[
d\bigl(U_{np^j}(k)-U_{np^{j-1}}(k)\bigr)=p^{3j}z.
\]

The expression in parentheses is an integer. Since \(p\nmid d\), Euclid's lemma for the prime power \(p^{3j}\) shows it is divisible by \(p^{3j}\).

Now write \(n=p^t n_0\), with \(p\nmid n_0\). The same two indices are \(n_0p^{j+t}\) and \(n_0p^{j+t-1}\). The preceding result, applied at level \(j+t\), proves (5.1). No coprimality assumption on the original \(n\) is needed. \(\square\)

## 6. Extension to every integer exponent

### Lemma 6.1: finite-difference continuation

Let \(P\in\mathbb Q[T]\) have degree at most \(D\), and let \(q\ge1\) be an integer. If \(P(a)\in q\mathbb Z\) for every positive integer \(a\), then \(P(a)\in q\mathbb Z\) for every integer \(a\).

**Proof.** Let \((\Delta_TP)(T)=P(T+1)-P(T)\). Newton's finite-difference identity gives

\[
P(T)=\sum_{r=0}^{D}(\Delta_T^rP)(1)\binom{T-1}{r}. \tag{6.1}
\]

Each coefficient

\[
(\Delta_T^rP)(1)
  =\sum_{a=0}^{r}(-1)^{r-a}\binom ra P(1+a)
\]

belongs to \(q\mathbb Z\). For every integer \(T\), the generalized binomial coefficient \(\binom{T-1}{r}\) is an integer. For negative upper arguments this follows from \(\binom{-u}{r}=(-1)^r\binom{u+r-1}{r}\), \(u\ge1\). Evaluating (6.1) proves the claim. This includes a zero polynomial without a degree convention issue, since any fixed bound \(D\) suffices. \(\square\)

### Theorem 6.2: normalized signed supercongruences

For every prime \(p\ge7\), positive integers \(n,j\), and integer \(k\),

\[
\boxed{
U_{np^j}(k)-U_{np^{j-1}}(k)
   \in p^{3(j+v_p(n))}\mathbb Z.
} \tag{6.2}
\]

**Proof.** Fix \(N=np^j\), \(M=np^{j-1}\), and write \(F=1+H\), where \(H\in x\mathbb Z[[x]]\). For every integer \(k\),

\[
F^{kN-1}\equiv
\sum_{a=0}^{N-1}\binom{kN-1}{a}H^a
\pmod{x^N}.
\]

It follows that \(U_N(k)\) is the value at \(T=k\) of the rational polynomial

\[
\mathcal U_N(T)=
\sum_{a=0}^{N-1}
 [x^{N-1}]\bigl(F'H^a\bigr)\binom{NT-1}{a}, \tag{6.3}
\]

whose degree is at most \(N-1\). The same holds for \(U_M\), so \(P(T)=\mathcal U_N(T)-\mathcal U_M(T)\) has degree at most \(N-1\), as \(M<N\). Proposition 5.1 proves the required divisibility for every positive integer \(T\). Lemma 6.1 extends it to every integer \(T\), including zero. \(\square\)

### Corollary 6.3: the exponent factor in the integer divisibility

Under the same hypotheses,

\[
\boxed{
Q_{np^j}(k)-Q_{np^{j-1}}(k)
   \in k\,p^{3(j+v_p(n))}\mathbb Z.
} \tag{6.4}
\]

This follows by multiplying (6.2) by \(k\) and applying Lemma 4.1. At \(k=0\), both \(Q\)-values vanish because their coefficient indices are positive. For \(k\ne0\), (6.4) implies

\[
v_p\bigl(Q_{np^j}(k)-Q_{np^{j-1}}(k)\bigr)
   \ge3j+3v_p(n)+v_p(k). \tag{6.5}
\]

These are lower bounds; equality is not asserted.

## 7. A logarithmic-derivative sequence

Define, for \(N\ge1\),

\[
L(N)=[x^{N-1}]\frac{F'(x)}{F(x)}
     =N[x^N]\log F(x).
\]

The logarithm is the formal logarithm over \(\mathbb Q\), and its derivative is \(F'/F\). Although \(\log F\) need not have integral coefficients, \(L(N)\) is an integer because \(F'F^{-1}\in\mathbb Z[[x]]\).

Since \(U_N(0)=L(N)\), Theorem 6.2 at \(k=0\) yields

\[
\boxed{
L(np^j)-L(np^{j-1})
   \in p^{3(j+v_p(n))}\mathbb Z
\qquad(p\ge7).
} \tag{7.1}
\]

This conclusion comes from the normalized polynomial at zero. Substitution of \(k=0\) directly into the unnormalized registered theorem would give only the identity \(0=0\).

## 8. A local p-adic exponent parameter

Fix a prime \(p\ge7\). For \(\kappa\in\mathbb Z_p\), define powers of \(F=1+H\) by

\[
F^\alpha=\sum_{a\ge0}\binom{\alpha}{a}H^a
\qquad(\alpha\in\mathbb Z_p).
\]

This is a well-defined element of \(\mathbb Z_p[[x]]\). Each coefficient involves only finitely many terms, and \(\binom{\alpha}{a}\in\mathbb Z_p\): for fixed \(a\), the rational polynomial \(\binom{T}{a}\) is continuous on \(\mathbb Z_p\), and its values on nonnegative integers are integral, so density and closedness give the assertion.

Define \(Q_N(\kappa)\) and \(U_N(\kappa)\) by (2.2), using these p-adic powers. Formula (6.3) still identifies \(U_N(\kappa)\) with the value of the same rational polynomial \(\mathcal U_N\). Lemma 4.1 also extends: both sides are polynomial functions of the exponent parameter and agree at every integer, hence

\[
Q_N(\kappa)=\kappa U_N(\kappa).
\]

### Corollary 8.1

For positive integers \(n,j\), let \(h=j+v_p(n)\). Then, for every \(\kappa\in\mathbb Z_p\),

\[
U_{np^j}(\kappa)-U_{np^{j-1}}(\kappa)
   \in p^{3h}\mathbb Z_p, \tag{8.1}
\]

and

\[
Q_{np^j}(\kappa)-Q_{np^{j-1}}(\kappa)
   \in\kappa p^{3h}\mathbb Z_p. \tag{8.2}
\]

**Proof.** For fixed indices, the normalized difference is a rational polynomial, hence a continuous \(\mathbb Q_p\)-valued function of \(\kappa\). Its values at positive integers belong to the closed set \(p^{3h}\mathbb Z_p\) by Proposition 5.1. Positive integers are dense in \(\mathbb Z_p\), so (8.1) follows. Multiply by \(\kappa\) to get (8.2). Equivalently, one can evaluate the finite Newton expansion (6.1), whose coefficients already lie in \(p^{3h}\mathbb Z\). \(\square\)

For nonzero \(\kappa\), (8.2) gives valuation at least \(3h+v_p(\kappa)\). At zero the unnormalized difference is zero; the normalized value remains the logarithmic-derivative congruence from Section 7.

This is a **local** assertion for a fixed prime and a p-adic parameter. It does not assert ordinary integer values, or membership in a global localization of \(\mathbb Z\), for arbitrary \(\kappa\in\mathbb Z_p\).

## 9. Cubic Möbius coefficients and a formal trilogarithm expansion

Return to a fixed **integer** \(k\), so the sequence \(S_k(N)=U_N(k)\) is globally integer-valued. Define, for \(N\ge1\),

\[
\beta_N(k)=\frac1{N^3}
   \sum_{d\mid N}\mu(N/d)U_d(k), \tag{9.1}
\]

where \(\mu\) is the Möbius function.

### Corollary 9.1

For every integer \(k\) and positive integer \(N\),

\[
\boxed{\beta_N(k)\in\mathbb Z[1/30].} \tag{9.2}
\]

If \(\gcd(N,30)=1\), then \(\beta_N(k)\in\mathbb Z\).

**Proof.** The numerator in (9.1) is an integer. Fix a prime \(p\ge7\) dividing \(N\), and write \(N=p^e m\), \(p\nmid m\). Terms with \(p\)-adic divisor exponent below \(e-1\) vanish because the Möbius factor contains a square. Pairing the remaining terms gives

\[
\sum_{d\mid N}\mu(N/d)U_d(k)
 =\sum_{d\mid m}\mu(m/d)
   \left(U_{dp^e}(k)-U_{dp^{e-1}}(k)\right).
\]

Every difference is divisible by \(p^{3e}\) by Theorem 6.2. Hence the numerator is divisible by the full \(p\)-part of \(N^3\), for every \(p\ge7\). Only the primes 2, 3, and 5 can remain in the reduced denominator. This proves (9.2). If \(N\) is coprime to 30, no denominator remains. \(\square\)

At \(k=0\), this applies to \(U_N(0)=L(N)\). For the unnormalized coefficients \(Q_N(k)=kU_N(k)\), the corresponding cubic Möbius coefficient is \(k\beta_N(k)\); in particular it is an integer multiple of \(k\) when \(\gcd(N,30)=1\).

Define the formal series \(\operatorname{Li}_3(x)=\sum_{a\ge1}x^a/a^3\in\mathbb Q[[x]]\). Möbius inversion applied to (9.1) gives

\[
U_N(k)=\sum_{d\mid N}d^3\beta_d(k).
\]

Consequently,

\[
\boxed{
\sum_{N\ge1}\frac{U_N(k)}{N^3}x^N
 =\sum_{d\ge1}\beta_d(k)\operatorname{Li}_3(x^d).
} \tag{9.3}
\]

This is a formal identity: the coefficient of \(x^N\) on the right is \(N^{-3}\sum_{d\mid N}d^3\beta_d(k)\), so only finitely many divisors contribute. No analytic convergence or choice of a complex logarithm is involved. The localization conclusion uses global integrality for integer \(k\) and cancellation at **every** prime \(p\ge7\); it is not inferred from the fixed-prime p-adic parameter statement in Section 8.

## 10. The prime cutoff has a real obstruction

The same cubic conclusion for all \(k\ge1\) at \(p=5\) is false. Recursive reconstruction from (2.1), using exact rational arithmetic, gives

\[
F(x)=1+x+56x^2+7355x^3+1290319x^4+264117464x^5+O(x^6).
\]

Taking the coefficient of \(x^5\) in \(F^5\) gives

\[
Q_5(1)=1{,}354{,}947{,}151,\qquad Q_1(1)=1,
\]

and hence

\[
Q_5(1)-Q_1(1)
 =1{,}354{,}947{,}150
 \equiv25\pmod{125}.
\]

In particular, this difference has 5-adic valuation 2. This finite counterexample rules out the unrestricted \(p=5\) extension. It does not rule out weaker exceptional-prime bounds or restricted exponent classes; those require separate statements and proofs.

## 11. Lean extraction plan and a concrete Codex task

The first target should be Theorem 6.2 for positive \(k\), followed by the signed and logarithmic cases. No new factorial-ratio arithmetic is needed for this extraction.

| Needed input | Pinned source declaration or proof location |
|---|---|
| Integral normalized factorial ratio, Gauss, relative cubic, carry | `OMA.A113424.arithmetic` |
| Discharged multiplicity-factorial budget | `OMA.A113424.Partition.fine_term_bound` |
| Passage from partition terms to fine exponential coefficients | `OMA.A113424.Partition.fineLog_exp_bounds` |
| Signed exponential coefficient congruence with the factor \(s\) | `A113424.h2_from_fine` |
| Integrality of \(F\) and the natural-slope Lagrange bridge | `PowerSeries.bala_inversion_transfer` |
| Both witnesses establishing Lemma 3.1 | `OMA.A113424.solution_of_arithmetic`, its `r = 60` and `r ≠ 60` branches |

The helper `clear_prime_denominator` and the signed-derivative helper in the accepted source are private. A separate module must provide accessible counterparts or use the underlying library lemmas; merely naming a private helper in a new import is not a valid extraction. The proof file's hyphenated repository filename is also not a ready-made Lean module name: set up a valid pinned source module in the repository's checker environment before adding downstream imports.

Suggested task to a coding agent:

> Read the pinned A113424 source and this note. Preserve the upstream statement and all attribution. Expose a public lemma proving (3.1), checking both exponent branches, without adding arithmetic assumptions. Prove the integral identity (4.1) for a unit formal series. Use it to prove (5.1), then formalize the finite-difference continuation lemma and the polynomial representation (6.3). Export (6.2), (6.4), and (7.1) in a new namespace. Treat the p-adic interpolation and Möbius-transform statements as separate subsequent corollaries, preserving their different parameter domains. Work against the same pinned Lean/Mathlib/checker environment as the accepted proof. Supply the complete source and an actual compilation and axiom-audit log; do not report the new results as Lean checked before that log exists. If the signed-polynomial layer is blocked by a missing library lemma, keep the positive-exponent normalized theorem as a completed separately stated milestone and document the remaining precise goal.

A successful formalization is a useful reusable contribution. Determining whether any of these explicit corollaries is new in the literature remains a separate source-review task.
