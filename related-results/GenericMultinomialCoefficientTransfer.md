# Generic multinomial coefficient-root cubic transfer

Prepared 2026-12-02.

**Status:** complete handwritten proof; an independent mathematical audit identified no gap under the stated hypotheses. The previously unspecified comparison of the coarse exponential factors is proved in Section 7. No Lean compilation, literature priority, or new named-problem solve is claimed. Finite computations in the companion checker validate formulas and boundaries; they are not the proof.

This note extracts a sufficient family from the arithmetic and partition method of the merged A113424 proof [1,2]. It preserves the predecessor credits to Fran Suskovic Stipanovic's A008978 formalization and Seiichi Manyama's Lagrange-inversion lemmas, and uses Ravi Bajaj's coefficient-root/Gauss construction [3,4]. The generic residue lemma below replaces A113424-specific threshold calculations.

## 1. Definitions and theorem

Let \(d_1,\ldots,d_r\) be positive integers and put

\[
D=\sum_{i=1}^r d_i,\qquad
A(n)=\frac{(Dn)!}{\prod_{i=1}^r(d_i n)!}\quad(n\geq1).
\]

Fix a positive integer \(c\). For the normalized result assume:

**(G1)** \(B(n)=A(n)/c\) is an integer for every \(n\geq1\).

**(G2)** For every prime \(\ell\) and positive integers \(m,j\),

\[
B(m\ell^j)-B(m\ell^{j-1})\in\ell^j\mathbb Z.
\]

Set \(B(0)=0\) and define

\[
E(x)=\exp\left(\sum_{a\geq1}\frac{B(a)}a x^a\right).
\]

There is a unique \(F\in1+x\mathbb Q[[x]]\) satisfying

\[
[x^n]F(x)^{cn}=A(n)\qquad(n\geq1).
\tag{1}
\]

Both \(E\) and \(F\) have integer coefficients, as proved below. Their signed integer powers are consequently also integral formal series.

Fix a prime \(p\geq5\) such that

\[
p\nmid c,\qquad \#\{i:p\nmid d_i\}\geq3.
\tag{2}
\]

For positive degree slope \(K\), integer exponent slope \(R\), and positive \(N\), put

\[
b_{K,R}(N)=[x^{KN}]F(x)^{RN}.
\]

### Theorem

Under (G1), (G2), and (2), for every \(N\) divisible by \(p\), every \(K\geq1\), and every nonzero integer \(R\),

\[
\boxed{
v_p\bigl(b_{K,R}(N)-b_{K,R}(N/p)\bigr)
\geq3v_p(N)+v_p(R).
}
\tag{3}
\]

Here \(v_p(0)=+\infty\), and \(v_p(R)\) means \(v_p(|R|)\). For \(R=0\), both positive-degree coefficients are zero. In particular, for \(N=np^j\),

\[
b_{K,R}(np^j)-b_{K,R}(np^{j-1})
\in p^{3j}\mathbb Z.
\tag{4}
\]

No coprimality requirement is imposed on \(K,R,R-cK,n\), or \(D\). The stronger exponent in (3) retains the additional factors when \(p\) divides \(n\) or \(R\). It is a bound at the fixed prime \(p\), not an assertion of divisibility by the full integer \(R p^{3v_p(N)}\) at other primes.

### Unnormalized corollary

For \(c=1\), (G1) and (G2) hold for every positive weight list. Thus (3) is unconditional for the uniquely defined root

\[
[x^n]F(x)^n=A(n)
\]

at every prime \(p\geq5\) for which at least three denominator weights are \(p\)-units. Section 9 proves the all-prime Gauss premise directly.

## 2. Gauss congruences give the integral series and its dilations

Define

\[
e_n=\frac1n\sum_{d\mid n}\mu(n/d)B(d).
\]

For a prime power \(\ell^a\) exactly dividing \(n\), write \(n=\ell^a u\). Pairing the only potentially nonzero Moebius terms at exponents \(a\) and \(a-1\) rewrites the numerator as

\[
\sum_{d\mid u}\mu(u/d)
\bigl(B(\ell^a d)-B(\ell^{a-1}d)\bigr).
\]

It is divisible by \(\ell^a\) by (G2). This holds for every prime dividing \(n\), so \(e_n\) is an integer. Moebius inversion and formal logarithms give

\[
E(x)=\prod_{n\geq1}(1-x^n)^{-e_n}
\in1+x\mathbb Z[[x]].
\tag{5}
\]

For every positive integer \(d\), the dilated sequence \(B_d(k)=B(dk)\) also has (G1) and (G2): use \(m'=dm\) in (G2). Therefore

\[
E_d(t)=\exp\left(\sum_{k\geq1}\frac{B(dk)}k t^k\right)
\in1+t\mathbb Z[[t]].
\tag{6}
\]

This dilation fact is essential for the coarse factors. Integrality of \(E\) alone is not a substitute.

Set \(T(x)=xE(x)^c\). Its linear coefficient is one, so its compositional inverse \(S\) belongs to \(x\mathbb Z[[x]]\). Define

\[
F(y)=E(S(y)).
\tag{7}
\]

Then \(F\) is integral and \(E(x)=F(xE(x)^c)\). Section 8 proves (1). Uniqueness in (1) also follows recursively: the coefficient of the new unknown \([x^n]F\) is \(cn\neq0\).

## 3. Relative multinomial scaling, with an elementary proof

All congruences in this section are in \(\mathbb Z_{(p)}\), the rationals whose denominators are prime to \(p\).

### Unit-block lemma

Let \(q=p^h\), where \(p\geq5\) and \(h\geq1\), and let

\[
U_q=\{u:1\leq u\leq q,\ p\nmid u\}.
\]

For every nonnegative integer \(a\),

\[
\prod_{u\in U_q}\left(1+\frac{aq}{u}\right)
\equiv1\pmod{q^3}.
\tag{8}
\]

**Proof.** Write \(S_1=\sum_u1/u\) and \(S_2=\sum_u1/u^2\). Multiplication by two permutes the units modulo \(q\). Comparing inverse-square sums modulo \(q\) gives \((1-1/4)S_2=0\). Since two and three are units at \(p\geq5\),

\[
S_2\in q\mathbb Z_{(p)}.
\]

The involution \(u\mapsto q-u\) gives

\[
2S_1
=\sum_{u\in U_q}\left(\frac1u+\frac1{q-u}\right)
\equiv-qS_2\pmod{q^2}.
\]

Thus \(S_1\in q^2\mathbb Z_{(p)}\). The second elementary symmetric sum of the inverses is \((S_1^2-S_2)/2\), which belongs to \(q\mathbb Z_{(p)}\). In the product expansion in (8), the linear and quadratic terms are therefore divisible by \(q^3\). Every term of degree at least three has that divisibility directly. QED.

Let

\[
P_p(t)=\prod_{1\leq u\leq t,\ p\nmid u}u,\qquad G=P_p(q).
\]

Splitting into consecutive blocks of length \(q\) and applying (8) yields

\[
P_p(aq)\equiv G^a\pmod{q^3}.
\tag{9}
\]

The factorial splitting identity

\[
t!=p^{\lfloor t/p\rfloor}\lfloor t/p\rfloor!\,P_p(t)
\]

now gives, for every positive \(m\),

\[
\frac{A(mq)}{A(mq/p)}
=\frac{P_p(Dmq)}{\prod_iP_p(d_i mq)}
\equiv G^{Dm-\sum_i d_i m}=1\pmod{q^3}.
\tag{10}
\]

All \(P_p\) factors are units; balance cancels the powers of \(p\). Normalization by \(c\) cancels from the ratio. We have proved

\[
\boxed{
\frac{B(mp^h)}{B(mp^{h-1})}
\in1+p^{3h}\mathbb Z_{(p)}.
}
\tag{11}
\]

Consequently, for a positive integer \(a\) with \(v_p(a)\geq v\geq1\),

\[
\frac{B(a/p)}{B(a)}\in1+p^{3v}\mathbb Z_{(p)}.
\tag{12}
\]

Inversion preserves the indicated subgroup. All these ratios exist: \(B(a)=A(a)/c>0\). This is the classical relative scaling mechanism, proved explicitly here to avoid concealing a division by a nonunit factorial ratio.

## 4. The generic residue estimate

Put

\[
\lambda(x)=\lfloor Dx\rfloor-\sum_{i=1}^r\lfloor d_i x\rfloor.
\]

It is nonnegative and periodic with period one. Let \(q=p^a\), and take positive residues

\[
x_i=u_i/q\in(0,1),\quad 1\leq i\leq C,
\qquad \sum_i x_i\in\mathbb Z.
\]

If \(u\) denominator weights are prime to \(p\), then

\[
\boxed{C+\sum_i\lambda(x_i)\geq\max(C,u+1).}
\tag{13}
\]

**Proof.** For each denominator weight let \(T_t=\sum_i\{d_t x_i\}\), and put \(T_D=\sum_i\{Dx_i\}\). These are integers because the sums before taking fractional parts are integers. If \(p\nmid d_t\), every fractional part contributing to \(T_t\) is positive, so \(T_t\geq1\). The other \(T_t\) are nonnegative. Also \(T_D\leq C-1\). Cancelling the linear terms gives

\[
\sum_i\lambda(x_i)=\sum_tT_t-T_D\geq u-(C-1).
\]

This proves the bound \(u+1\); nonnegativity of \(\lambda\) also proves the bound \(C\). QED.

Under (2), the right side is at least \(\max(C,4)\). Zero residues may be omitted. Repeated parts are counted repeatedly. For A113424 the weights are \((3,2,1)\); (13) replaces the special threshold calculation at \(1/6\) and \(5/6\).

Since \(p\nmid c\), Legendre's formula gives

\[
v_p(B(a))=
\sum_{l\geq1}\lambda\left(\left\{\frac a{p^l}\right\}\right).
\tag{14}
\]

## 5. Fine partition terms and all factorial denominators

Fix a nonzero signed integer \(s\), and write

\[
N=mq,\quad q=p^h,\quad h=v_p(N)\geq1,\quad p\nmid m,
\qquad t=v_p(s)\geq0.
\]

Consider a nonempty partition of a positive multiple of \(q\) into positive parts \(a\) not divisible by \(q\). Write its multiplicities as \(m_a\), and set

\[
C=\sum_a m_a,\quad
L=\sum_a v_p(m_a!),\quad
v=\min_{m_a>0}v_p(a)<h.
\]

At each prime-power level define

\[
W_l=\sum_a m_a\left(
\mathbf1_{p^l\nmid a}
+\lambda\left(\left\{\frac a{p^l}\right\}\right)\right).
\]

For each \(l=v+1,\ldots,h\), the partition total is divisible by \(p^l\) and some residue is nonzero. Equation (13) gives \(W_l\geq4\). At the final level every part has nonzero residue, so \(W_h\geq C\).

The factorial estimate \(v_p(M!)\leq M/(p-1)\) gives

\[
4L\leq(p-1)L\leq C.
\]

It follows that

\[
\sum_{l=v+1}^hW_l\geq3(h-v)+L.
\tag{15}
\]

Indeed, if \(L=0\), use four at every level. If \(L\geq1\), the final level supplies \(W_h\geq C\geq4L\geq3+L\), and each earlier level supplies at least three.

For each active part, (14) and \(v_p(a)<h\) give

\[
v_p\left(\frac{NB(a)}a\right)
\geq\sum_{l=1}^h\left(
\mathbf1_{p^l\nmid a}
+\lambda\left(\left\{\frac a{p^l}\right\}\right)\right).
\]

The indicator sum is exactly \(h-v_p(a)\). Thus the partition term

\[
U_{\boldsymbol m}
=\prod_a\frac{(sN B(a)/a)^{m_a}}{m_a!}
\]

has valuation

\[
v_p(U_{\boldsymbol m})
\geq Ct+\sum_{l=1}^hW_l-L
\geq t+3(h-v).
\tag{16}
\]

Every multiplicity factorial is included in \(L\). In particular, every such term is \(p\)-integral. Negative \(s\) only changes signs.

Pair it with

\[
V_{\boldsymbol m}
=\prod_a\frac{(sN\widetilde B(a)/a)^{m_a}}{m_a!},
\qquad
\widetilde B(a)=
\begin{cases}
B(a/p),&p\mid a,\\
0,&p\nmid a.
\end{cases}
\]

If \(v=0\), an active part is not divisible by \(p\), so \(V_{\boldsymbol m}=0\), and (16) already gives valuation at least \(t+3h\) for the difference.

If \(v\geq1\), positivity of \(B\) and \(s\neq0\) allow the ratio, and (12) gives

\[
\frac{V_{\boldsymbol m}}{U_{\boldsymbol m}}
=\prod_a\left(\frac{B(a/p)}{B(a)}\right)^{m_a}
\in1+p^{3v}\mathbb Z_{(p)}.
\]

Together with (16), this again gives

\[
\boxed{
v_p(U_{\boldsymbol m}-V_{\boldsymbol m})\geq3h+t.
}
\tag{17}
\]

This is not an assertion for arbitrary signed or vanishing input sequences \(B\); the factorial-ratio input is positive and nonzero.

## 6. Fine coefficient estimates on the required degrees

Define

\[
H_U(x)=\exp\left(sN\sum_{q\nmid a}\frac{B(a)}a x^a\right),
\]

\[
H_V(x)=\exp\left(sN
\sum_{\substack{q\nmid a\\p\mid a}}\frac{B(a/p)}a x^a\right).
\tag{18}
\]

Expanding into a product over part sizes gives exactly the terms from Section 5. Therefore, for every positive degree \(J\) divisible by \(q\),

\[
[x^J]H_U\in\mathbb Z_{(p)},\qquad
[x^J](H_U-H_V)\in p^{3h+t}\mathbb Z_{(p)}.
\tag{19}
\]

At degree zero the upper coefficient is one and the difference is zero, so (19) holds there too. No assertion about all other degrees is needed. At each fixed degree only finitely many partitions contribute.

## 7. Coarse factors and the complete companion transfer

Define

\[
G_U(x)=\exp\left(sN\sum_{q\mid a}\frac{B(a)}a x^a\right)
=E_q(x^q)^{sm},
\]

\[
G_V(x)=\exp\left(sN\sum_{q\mid a}\frac{B(a/p)}a x^a\right)
=E_{q/p}(x^q)^{sm}.
\tag{20}
\]

By (6), both are integral series, including when \(s\) is negative. Both are supported on degrees divisible by \(q\).

The logarithm of their ratio is

\[
Q(x)=sm\sum_{k\geq1}
\frac{B(qk)-B(qk/p)}k x^{qk}.
\tag{21}
\]

Write \(e=v_p(k)\). Relative scaling (11), applied at level \(h+e\), and integrality of \(B(qk/p)\) give

\[
v_p(B(qk)-B(qk/p))\geq3(h+e).
\]

Because \(p\nmid m\), the coefficient at \(x^{qk}\) in \(Q\) has valuation at least

\[
t+3(h+e)-e=3h+t+2e\geq3h+t.
\tag{22}
\]

We use an elementary exponential estimate. If \(Q(0)=0\) and its coefficients belong to \(p^a\mathbb Z_{(p)}\), where \(a\geq1\) is an integer, then the coefficients of \(\exp(Q)-1\) lie in the same ideal. Indeed, a coefficient of \(Q^l/l!\) has valuation at least \(la-v_p(l!)\geq a\), because \(v_p(l!)\leq l-1\).

Taking \(a=3h+t\), and using integrality of \(G_V\) and \(G_U=G_V\exp(Q)\), we obtain

\[
G_U-G_V\in p^{3h+t}\mathbb Z_{(p)}[[x]].
\tag{23}
\]

The exact factorizations are

\[
E(x)^{sN}=G_UH_U,\qquad
E(x^p)^{sN/p}=G_VH_V.
\]

Subtract them as

\[
G_UH_U-G_VH_V
=(G_U-G_V)H_U+G_V(H_U-H_V).
\tag{24}
\]

Extract degree \(KN\), where \(K\geq1\). That degree is divisible by \(q\). Because the coarse factors are supported on multiples of \(q\), the convolutions in (24) use only fine coefficients at degrees divisible by \(q\). Those are precisely the coefficients covered by (19). Every product contributing to (24) therefore has valuation at least \(3h+t\).

Put

\[
C_{K,s}(N)=[x^{KN}]E(x)^{sN}.
\]

Substitution \(x\mapsto x^p\) in the lower term proves

\[
\boxed{
C_{K,s}(N)-C_{K,s}(N/p)
\in s\,p^{3h}\mathbb Z_{(p)},\qquad h=v_p(N).
}
\tag{25}
\]

For nonzero \(s\), this ideal means valuation at least \(3h+v_p(s)\). For \(s=0\), both positive-degree coefficients are zero. This proves the complete signed companion transfer, including the coarse factors and their convolution; no comparison lemma remains unstated.

## 8. Lagrange inversion, signed slopes, and the exceptional slope

The inverse \(S\) from (7) satisfies

\[
S(y)=yE(S(y))^{-c}.
\]

Formal Lagrange--Bürmann inversion applies to \(F(y)^{RN}=E(S(y))^{RN}\) for signed integer \(R\), since \(E\) is a unit. For \(M=KN\),

\[
[y^M]F(y)^{RN}
=\frac{RN}{M}[x^{M-1}]E'(x)E(x)^{RN-cM-1}.
\tag{26}
\]

First take \(K=1,R=c\). The right side is

\[
c[x^{N-1}]\frac{E'}E=cB(N)=A(N),
\]

proving (1).

For general \(K,R\), set the signed integer \(s=R-cK\). If \(s\neq0\), differentiating \(E^{sN}\) in (26) gives the exact identity

\[
s\,b_{K,R}(N)=R\,C_{K,s}(N).
\tag{27}
\]

Subtract it at \(N\) and \(N/p\), and use (25):

\[
s\bigl(b_{K,R}(N)-b_{K,R}(N/p)\bigr)
\in Rs\,p^{3h}\mathbb Z_{(p)}.
\]

Cancelling the nonzero rational \(s\) gives the required bound \(3h+v_p(R)\). This is valid even when \(p\mid(R-cK)\): the full factor \(s\) was retained in (25), rather than treated as a unit.

If \(s=0\), then \(R=cK\) and

\[
b_{K,R}(N)=A(KN).
\]

Let \(e=v_p(K)\). Relative scaling at level \(h+e\) gives valuation at least \(3(h+e)\) for the adjacent difference. Since \(p\nmid c\), \(v_p(R)=e\), and \(3(h+e)\geq3h+e\) gives the required bound. The case \(R=0\) is the already noted zero-coefficient identity.

The differences are integers by Section 2, so their local valuation bounds give divisibility in \(\mathbb Z\). This completes the proof of (3) and (4).

## 9. Why c = 1 has no unproved integrality or Gauss premise

For \(c=1\), integrality of \(B=A\) is the ordinary multinomial formula. To prove (G2), introduce

\[
P(x_1,\ldots,x_r)
=\frac{(x_1+\cdots+x_r)^D}{x_1^{d_1}\cdots x_r^{d_r}}.
\]

Then \(A(n)=\operatorname{CT}(P^n)\). Regard the \(r^D\) ordered words contributing to \((x_1+\cdots+x_r)^D\) as distinct alphabet symbols. Label each by its Laurent monomial exponent vector after the denominator shift. Thus \(A(n)\) counts length-\(n\) words in this finite alphabet with total exponent vector zero.

Let \(O_d\) be the number of cyclic rotation orbits of primitive length-\(d\) words with zero total exponent. A length-\(n\) word of minimal period \(d\mid n\) repeats its primitive block \(n/d\) times. Its total exponent is zero if and only if the block's exponent is zero, since the exponent lattice is torsion-free. Consequently

\[
A(n)=\sum_{d\mid n}d\,O_d.
\tag{28}
\]

For \(n=mp^j\), compare this with the divisor sum at \(n/p\). Common divisors cancel. Every remaining divisor \(d\) has \(v_p(d)=v_p(n)\geq j\). Therefore

\[
A(mp^j)-A(mp^{j-1})\in p^j\mathbb Z.
\]

This proves (G2) at every prime, including two and three, and completes the unnormalized corollary without assuming division by \(A(1)\).

## 10. Scope and relationship to existing repository results

The new conclusion here concerns coefficient families of the integral companion exponential and the implicitly defined root. It is not merely the classical scaling of \(A(n)\) itself.

| Existing note | Input and conclusion | Relationship |
| --- | --- | --- |
| CoefficientPowerGaussBaseline.md | Integral normalized Gauss input; root integrality and universal coefficient \(p^j\) tower | Supplies the integral construction; the partition and relative estimates here supply the extra powers |
| BalancedFactorialRatioCubicTowers.md | Balanced factorial ratios themselves have cubic adjacent scaling | Arithmetic input, also proved in Section 3; does not alone transfer through the exponential/root construction |
| CoefficientFramingCubicTower.md | Kernels \((1+x)^\alpha(1-x)^\beta\), with period-two logarithmic derivative | Different sufficient coefficient family; its special kernel form is not assumed here |
| MultinomialPowerFrobeniusTowers.md | Sums of powers of multinomial coefficients, including a multivariate coefficientwise theorem | Different objects, although both methods use carries and scaling |
| CyclotomicRationalFramingTower.md | Quadratic towers for finite cyclotomic rational products | Different input and modulus; no arbitrary framing-preservation claim is used here |

Important boundaries:

- (G1) and (G2) must be verified for each normalized \(c\). Taking \(c=A(1)\) does not automatically satisfy them: weights \((2,2,2)\) have \(A(1)=90\), while \(A(3)=17153136\) is not divisible by 90.
- At least three \(p\)-unit denominator weights is sufficient, not necessary. Failure of that condition does not prove that the congruence fails.
- No complete normalized assertion is made at primes dividing \(c\).
- No cubic conclusion is claimed here at \(p=2\) or \(p=3\). The Gauss construction there is valid; the cubic unit-block and partition steps require separate analysis.
- If a normalized root exists, its \(c\)th power is the unnormalized root. The unnormalized theorem alone covers only the corresponding multiples of the normalized exponent slope.
- Finite experiments do not establish the universal theorem, the normalized premises, or novelty.
- The proof is under the stated arithmetic hypotheses; the c=1 corollary is unconditional. It uses exact residues, factorial valuations, formal series, and Lagrange inversion. RH and GRH are not hypotheses.

## 11. Validation and formalization

The companion checker should verify with exact arithmetic:

1. defining diagonal coefficients and the Lagrange bridge, including signed slopes;
2. both degree and exponent slopes, especially \(R=cK\) and \(p\mid(R-cK)\);
3. indices carrying extra powers of \(p\), testing \(3v_p(N)+v_p(R)\);
4. unit-block moments, relative scaling, and every partition denominator;
5. the safe \(c=1\) unequal-weight family, alongside established normalized inputs such as A113424;
6. excluded-prime cases labelled exploratory, without promoting them into the theorem.

The next formal task is to abstract the A113424 Lean implementation with weight, normalization, and degree-slope parameters, replace its special Landau row by (13), and verify (18)--(27). This document is a complete handwritten argument, not a Lean certificate. Literature priority remains unestablished.

## 12. Sources and attribution

1. A113424 proof pull request: https://github.com/lefttosolve2/open-math-agents/pull/122694
2. Inspected A113424 source at commit 51d27521bec73ac151ad751bf18e9eb09167940c: https://github.com/lefttosolve2/open-math-agents/blob/51d27521bec73ac151ad751bf18e9eb09167940c/proofs/oeis-a113424.lean
3. A008978 predecessor, credited to Fran Suskovic Stipanovic: https://github.com/lefttosolve2/open-math-agents/pull/108457
4. Ravi Bajaj's coefficient-root/Gauss baseline: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/CoefficientPowerGaussBaseline.md
5. Balanced factorial-ratio theorem: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/BalancedFactorialRatioCubicTowers.md
6. Two-parameter coefficient theorem: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/CoefficientFramingCubicTower.md
7. Multinomial-power theorem: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/MultinomialPowerFrobeniusTowers.md
8. Cyclotomic rational-framing theorem: https://github.com/rbajaj5/a183068-supercongruence/blob/e6955c6a329a713e7ed7b3f1dca165f587131c90/related-results/CyclotomicRationalFramingTower.md
9. OEIS A113424: https://oeis.org/A113424
10. Classical scaling background, Meštrović's survey: https://arxiv.org/abs/1111.3057

The A113424 source separately credits Seiichi Manyama's formal Lagrange-inversion lemmas. A generic implementation should preserve that attribution. No source listed here is presented as a priority certificate for the full theorem.

