# A finite direction test for individual coefficients in any degree

**Theorem S4 · Audited proof draft.** This gives a sufficient condition for
eliminating the linear contribution to the exceptional count for
**each individual coefficient**, with a stronger bound for unit
values and for the constant term. The test
uses the leading terms of the level series modulo $p$. It applies
to constant outputs, as in the original expression grammar.
It gives no bound independent of $N$ and does not resolve an
isolated match.

> See the [exceptional-pair theorem](RectangularBoxExceptionalPairs.md)
> and the [audit and sources](RectangularBoxExceptionsAudit.md).
> No example of a prime giving a positive-degree $W$ is claimed.
> No priority claim is made.

## 1. A condition on the reduction

Fix $x>0$ integral, $p\ge5$, and the primitive residue ball $B$
of S1 with fixed content $\mu$ and degree $d>m$. Write the
[level series](RectangularBoxIndividualFunctions.md#1-the-analytic-family-and-its-roots)
after removing that content as

```math
H(Y,Z,T)=p^{-\mu}G_{x,Y,Z}(T)=\sum_{i\ge0} H_i(Y,Z) T^i,\qquad
H_i=p^{-\mu}\gamma_i A_{2i+4}(x,Y,Z).
```

The polynomials $H_i$ have total degree at most $2i$ and tend
in Gauss norm to zero. Make the following tests in
the **polynomial ring**, before restricting to the ball.

1. All $H_i$ have integral coefficients. For $i>d$ all their
   coefficients are divisible by $p$.
2. Let $L(Y,Z)$ be the homogeneous part of degree $2d$ of
   $H_d$ reduced modulo $p$. Require $L(b,c)\ne0$ for every
   $(b,c)\in\mathbb F_p^2\setminus\{(0,0)\}$.

The tests are finite. The [moment bound](RectangularBoxLevelLaw.md#2-interpolate-the-dilation)
controls the Gauss norm in the side variables before evaluation,
so the terms of moment index greater than $\mu+1$ vanish modulo
$p^{\mu+1}$ before division by $p^\mu$. To check the second test
it suffices to check $(1,c)$ for $c\in\mathbb F_p$ and $(0,1)$.

**Conclusion.** If both tests pass, for each size bound $s$ in the original
grammar the count in S1 satisfies

* $M_s(N)=O_{p,x,B,s}(\sqrt N)$ for nonzero matches,
* $O_{p,x,B,s,\varepsilon}(N^\varepsilon)$ for matches to
  **units** or for matches to $w_0$ when $m=0$, for every $\varepsilon>0$.

More precisely a nonzero constant lower coefficient is impossible
on any nonconstant rational polynomial parametrization in $B$ whose
maximum coordinate degree is preserved by the rescaling below.
A unit constant is impossible even when the degree drops.
An identically zero coefficient is outside this assertion.

Test 1 is a global condition. The values $\mu,d$ at a single
integer box do not automatically give it. For a single proposed
parametrization, it suffices in Test 2 to check just the direction
constructed next.

## 2. Rescaling a polynomial path

Suppose $Y=P(t), Z=Q(t)$ with $P,Q\in\mathbb Q[t]$ are not both
constant, and a parameter ball maps into $B$. After translation by
a rational center in this ball write
$P(t)=\sum P_i t^i$, $Q(t)=\sum Q_i t^i$. Their constant terms are
$p$-integral. Choose an algebraic $\lambda\ne0$ of valuation

```math
\max_{i\ge1}\left\{\frac{-v_p(P_i)}i,\frac{-v_p(Q_i)}i\right\},
```

omitting zero coefficients. Work over a finite extension containing
$\lambda$, with valuation ring $\mathcal O$, uniformizer $\pi$ and
residue field $k$. Both $P(\lambda u),Q(\lambda u)$ are integral
polynomials. Let $h\ge1$ be the largest exponent surviving in either
reduction, and let $(b,c)$ be the pair of coefficients at $u^h$
in those reductions. The direction $[b:c]$ belongs to
$\mathbb P^1(\mathbb F_p)$, even if the scaling is ramified.
If both entries are nonzero their ratio is the reduction of the
rational unit $P_h/Q_h$.

Put $a_i(u)=H_i(P(\lambda u),Q(\lambda u))$ and $a=a_d$. Then
$\deg\bar a_i\le 2ih$ for reductions modulo $\pi$, with
$\deg\bar a=2dh$ by Test 2. Further, $a(0)$ is a unit since the
center lies in $B$. At finite precision the substituted polynomials
can have degrees above $2ih$. The next step accounts for those
terms.

## 3. Keeping the degree bound through preparation

First assume $h=\max(\deg P,\deg Q)$. Then $\deg a_i\le 2ih$
before reduction. The polynomial $a$ has degree $l=2dh$ with
unit leading and constant coefficients. Use the ring

```math
\mathcal R=\mathcal O[u,1/a]
```

and its $\pi$-adic completion. Write $L_b$ for the additive set
of fractions $P_0(u)/a^e$ with $e\ge0$ and
$\deg P_0\le le+b$, including zero. Then $L_bL_c\subseteq L_{b+c}$
and $L_b\cap\pi\mathcal R=\pi L_b$. For the latter, reduction
embeds into $k(u)$ on $\mathcal R/\pi$, so a zero reduction forces
every numerator coefficient divisible by $\pi$. Representatives
of elements of $L_b$ modulo $\pi$ can be lifted within $L_b$ by
lifting just the numerator.

We claim the monic preparation of $\sum a_iT^i$ in the completion
has coefficients $w_j$ in the closures of $L_{2h(j-d)}$.
Start with $V_1=a$, $W_1=\sum_{j=0}^d (a_j/a)T^j$. Maintain
finite polynomial lifts $V_n,W_n$ of a factorization modulo $\pi^n$
such that

```math
[T^i]V_n\in L_{l+2hi},\qquad
[T^j]W_n\in L_{2hj-l},\qquad W_n\text{ monic of degree }d.
```

Each coefficient of the error in degree $i$ belongs to $L_{2hi}$,
even after division by $\pi^n$ by the saturation just proved.
Its reduction is a polynomial in $T$ since the $a_i$ tend to zero.
Divide this reduction by $\bar W_1$. Cancelling a term at degree
$i\ge d$ with $T^{i-d}\bar W_1$ gives a quotient coefficient
with bound $2hi=l+2h(i-d)$. Every new term at degree $i-d+j$ has
bound $2hi+2hj-l=2h(i-d+j)$. Thus the quotient has the bounds
for $V_n$, and the remainder divided by $\bar a$ has the bounds
for $W_n$ and degree below $d$. Lift both corrections and add them
times $\pi^n$. This gives the claimed lifts at precision $n+1$,
by the usual linearized product since $V_n\equiv a\bmod\pi$.

Evaluation as formal power series at $u=0$ is injective even
modulo $\pi^n$ because $a(0)$ is a unit. For small $u$ the resulting
analytic series give the actual prepared coefficients. Indeed the
lifts converge on each sufficiently small closed ball, the unit
condition persists there, and preparation is unique. A constant
match on the parameter ball therefore makes each finite lift
congruent to that constant as a formal series, by analytic uniqueness
and the coefficientwise $\pi^n$ error of the lift.

For $j\lt d$ each such lift has numerator degree **strictly below**
its denominator degree. If it equals a nonzero constant modulo
$\pi^n$, clear the denominator. Its leading coefficient is a unit
and the degree comparison is impossible. Choosing $n$ large enough
to see the constant proves the first assertion.

## 4. Degree drops and the count

If $h<\max(\deg P,\deg Q)$, the same preparation works without
the degree bounds. At the first step $\bar w_j=\bar a_j/\bar a$.
For $j\lt d$ the numerator has degree at most $2jh\lt 2dh=\deg\bar a$.
This excludes a nonzero constant reduction. Thus a **unit** match
is impossible on any such path. Higher terms of $P,Q$ invisible in
the reduction could return in later lifts, so the same degree argument
does not exclude all nonunit constants on paths of reduced degree.

There is a further case. If $m=0$, then $H_0=12p^{-\mu}\gamma_0$
is a nonzero scalar. A nonzero constant $w_0$ would make the
coefficient $[T^0]V=H_0/w_0$ constant on a small parameter disc.
Its formal series at $u=0$ would also be constant. But its reduction
is $\bar a$ of degree $2dh>0$, a contradiction by the same
injectivity as in Section 3. This step allows degree loss.

Every nonconstant affine path has $h=1$ and preserves its degree.
The original expression grammar has only finitely many constant
outputs at bounded size. A polynomial family from S1 requires a
constant match to one of these values on a parameter ball, by the
last step of that proof. Thus all linear contributions are excluded,
and for unit matches or $w_0$ with $m=0$ all polynomial
contributions are excluded.
This proves both estimates. For unit matches one can add the locally
constant condition $w_j\in\mathbb Z_p^\times$ to S1 or restrict to
the finitely many unit outputs.

### An additional test for nonunits

**S4a.** Keep both tests in Section 1. Fix $0\le j\lt d$ with

```math
 v_p(\gamma_i)\ge v_p(\gamma_j)=\mu+e<\infty
 \quad(0\le i\le j),\qquad e\ge0.
```

Assume $A_{2j+4}(0,b,c)$ is nonzero modulo $p$ on every
projective direction over $\mathbb F_p$. Then all exact matches
to a nonzero $w_j$ through fixed size $s$ in the original grammar
have count $O_{p,x,B,s,\varepsilon}(N^\varepsilon)$, even when
the target is a nonunit.

Indeed take the lifts without degree bounds on the rescaled path.
Write $V_i=[T^i]V$ for the coefficients in the completed ring of
Section 3. We have $\bar V_0=\bar a$, a unit in the localization,
and $\bar V_i=0$ for $i>0$. Thus $V_0$ is a unit there after
completion. All $a_i$ through $j$ are divisible by $p^e$. From

```math
 a_i=V_0 w_i+\sum_{l=1}^i V_l w_{i-l}
```

we obtain $p^e\mid w_i$ through $j$ by induction. Divide the
equation at $j$ by $p^e$ **before** reduction modulo $\pi$. We get

```math
 \overline{w_j/p^e}=\frac{\overline{a_j/p^e}}{\bar a}.
```

The numerator has degree exactly $2jh$ by homogeneity and the
additional direction test. It is nonzero and of smaller degree
than the denominator. As in Section 3, this excludes constancy
on the original parameter ball. This works for every polynomial
path from S1 regardless of degree loss, proving the count. For
$j=0$ and $m=0$, the extra hypotheses follow from Test 1 and
$A_4=12$, recovering the earlier constant-term argument.

## 5. An explicit direction calculation

For even $n\ge4$ take the coefficient of $X$ in the numerator
defining $A_n$. This gives the following polynomial identity, with
the removable factors cancelled before evaluation.

```math
 A_n(0,b,c)
 =n\frac{(b+c)^{n-1}-b^{n-1}-c^{n-1}}{bc(b+c)}.
```

In particular, with $Q=b^2+bc+c^2$,

```math
 A_6(0,b,c)=30Q,\qquad A_8(0,b,c)=56Q^2.
```

Suppose $p\ge11$, $p\equiv2\pmod3$, $d=2$ and
$v_p(\gamma_2)=\mu$. Then Test 2 passes. Indeed
$L$ is a nonzero multiple of $A_8(0,b,c)$ by homogeneity, and
$Q$ has no nontrivial zero. For $c\ne0$ a zero would give a
nonidentity cube root of unity in $\mathbb F_p$ and for $c=0$
the assertion is immediate. For $p\equiv1\pmod3$
with $p\ge11$, the two cube roots of order three give two
vanishing directions. These are tests of the shape polynomial.
The hypotheses about the prime-dependent moments and Test 1
still have to be checked separately.

In the $p\equiv2\pmod3$ case above, additionally assume Test 1
and $v_p(\gamma_0)\ge v_p(\gamma_1)\ge v_p(\gamma_2)=\mu$
with all three valuations finite. Then S4a applies to both $j=0$
and $j=1$. The required lower direction forms are $12$ and $30Q$.
Thus the subpower bound holds for each individual coefficient in
this conditional degree-two case, including nonunits.

See the [finite checks](../verification/related/verify_rectangular_box_exceptions.py)
for the shape calculation, including directions with $bc(b+c)=0$.
