# A conditional obstruction to rational formulas for a box coefficient

**Theorem.** Suppose a prime $p\ge11$ satisfies $p^3\mid H_2$ and
$v_p(H_4)=1$, with $H_i=\sum_{t=1}^{p-1}t^{-i}$. Suppose also that
the constant term $g_0$ of the [level series](RectangularBoxLevelLaw.md)
is nonzero. For positive integer triples with

```math
M=x^2+y^2+z^2+xy+yz+zx\not\equiv0\pmod p,
```

the monic level polynomial is $W(T)=T-\alpha(x,y,z)$.
**No rational function of the three sides over $\mathbb Q_p$ gives
$\alpha$ throughout even one open residue ball in this domain.**
Even a finite list of rational functions with arbitrary selection
between them cannot cover all these integer triples.

> **Audited conditional draft · odd primes only.** This concerns rational
> dependence on the sides for a fixed prime. It does not prove
> irrationality at an individual box, exclude algebraic or other elementary
> functions, or assert that such a prime exists. The [coefficient formulas](RectangularBoxCoefficients.md)
> compute every specified digit unconditionally. See the
> [audit and source comparison](RectangularBoxCoefficientAudit.md).
> No priority claim is made.

The proof uses a change of variables near the surface $M=0$. A hypothetical
rational formula would reduce there to a rational solution of a polynomial
equation whose only possible rational roots would be constant. The equation
also forces a nonconstant root.

Run the finite checks from the repository root with
```sh
python3 verification/related/verify_rectangular_box_coefficients.py
```

## 1. Set up the linear case

Use $G(T)=\sum g_jT^j$ of the [level law](RectangularBoxLevelLaw.md#2-interpolate-the-dilation),
viewing each $g_j$ as a polynomial in $x,y,z$. Write $v$ for $v_p$ on
scalars and for the minimum coefficient valuation on polynomials.
The previous [two-term calculation](RectangularBoxLevelLaw.md#5-what-a-higher-order-prime-would-change)
gives coefficientwise

```math
p^{-6}G(T)\equiv-\frac{3H_2}{2p^3}+
\frac{6-5MT}{4}\frac{H_4}{p}\pmod{p^2}.
```

In particular $g_0=p^{6+\delta}u$ and $g_1=p^6 b M$ with
$\delta\ge0$ finite and $u,b$ scalar units. Indeed $g_0$ is constant and
$g_1$ is a scalar multiple of $A_6=30M$ by (4)–(5) of the level law.
The hypothesis $g_0\ne0$ holds, for example, if $p^4\mid H_2$ and
$v_p(H_4)=1$. For unit $M$, preparation gives degree one and
$v_p(\alpha)=\delta$ by evaluating at zero. If $g_0=0$ the linear
polynomial is simply $T$, explaining the exclusion.

Set

```math
Y=\frac{-u p^\delta}{bM\alpha},\qquad
B_j=-\frac{g_j}{p^6u}(-u/b)^j p^{(j-1)\delta}\quad(j\ge2).
```

Substitution into $G(\alpha)=0$ gives the unit equation

```math
Y=1+\sum_{j\ge2} B_j M^{-j}Y^{1-j}.
\tag{1}
```

It has exactly one unit solution at each such triple, since the correction
is a strict contraction there. We next locate its first nonconstant terms.

## 2. The critical rescaling has finite support

Put $J=(p-5)/2\ge3$. We claim

```math
\kappa=\min_{j\ge2} v(B_j)/j>0,\qquad
\text{all minimizing indices lie in }[2,J].
\tag{2}
```

The [level law](RectangularBoxLevelLaw.md#3-two-coefficients-that-bound-the-degree)
gives $v(g_j)\ge2j+4$ for $j\le J$ and $v(g_J)=p-1=2J+4$.
For the equality the leading shape $A_{p-1}$ is a unit polynomial,
as is seen at $(1,0,0)$. The candidate ratio at $J$ is
$(2+\delta)(1-1/J)$. It suffices to show
$v(g_j)>6+(2-2/J)j$ for $j>J$.

Here are the tail details. The contribution with index $k$ in (3) of
the level law has degree at most $k-1$ in $T$ and order at least
$2k+v(S_k)-v(k)-\lfloor\log_p(2k+1)\rfloor$.
Reflection gives $v(S_k)\ge1$ always and at least 2 if
$p-1\nmid 2k$. At $h=(p-1)/2$ it also gives at least 2.

- At $k=h$ the top coefficient of the moment is $A_{p+1}/(p(p+1))$.
  It is integral because the mixed third difference of $X^{p+1}$
  vanishes modulo $p$ by Frobenius. Cancel the nonzero denominator
  polynomial $xyz(x+y+z)$ over $\mathbb F_p$ before evaluating.
  The order at degree $h-1$ is thus at least $2h+2$.
- For $h\lt k\le p-2$ the top coefficient has unit denominator
  $(2k+1)(2k+2)$. The order at degree $k-1$ is at least $2k+2$,
  and at lower degrees at least $2k+1$. These bounds exceed the target
  at $j=k-1$ and $j\le k-2$ respectively.
- For $p-1\le k\lt 2p$ the order is at least $2k$ since the logarithmic
  loss is 1 and $v(S_p)\ge2$. This exceeds $6+(2-2/J)(k-1)$.
- For $k\ge2p$, both losses are at most $k/p$. Indeed if
  $e=\lfloor\log_p(2k+1)\rfloor\ge2$, then
  $k\ge(p^e-1)/2\ge ep$. The lower bound
  $2k+1-2k/p$ exceeds $6+(2-2/J)(k-1)$ at $k=2p$ and has larger slope.

This proves (2). These estimates concern polynomial coefficients before
specializing the sides.

## 3. A minimizing term survives on the quadric

We need the following fact over an algebraic closure of $\mathbb F_p$.
For $2\le j\le J$, $A_{2j+4}$ is not identically zero on $M=0$.
Here $A_n$ is the mixed third difference of the $n$th power divided by
$D=xyz(x+y+z)$ as in the level law.

Take the four entries $x,y,z,-x-y-z$ and their elementary symmetric
functions $e_i$. On the quadric, $e_1=e_2=0$, $e_3=L$, $e_4=N$.
All pairs $L,N$ occur by taking the roots of $q^4-Lq+N$. The three
squared sums $(x+y)^2,(x+z)^2,(y+z)^2$ are roots, with multiplicity,
of $q^3-4Nq-L^2$ by expansion. Thus for $n=2j+4$ the numerator
$D A_n$ is the difference between the power sum of degree $n$ for
the quartic and that of degree $n/2$ for the cubic.

Compare coefficients of $L^{2a}N^{b+1}$ for $3a+2b=j$, $a,b\ge0$.
The identity $\sum_{m\ge1}(\sum_i u_i^m)t^m/m=-\log\prod_i(1-u_i t)$
applied through degree $n\lt p$ uses only unit denominators. Using
$1-Lt^3+Nt^4$ and $1-4Nt^2-L^2t^3$ respectively, the two
coefficients are nonzero and their ratio is

```math
R(a,b)=\frac{2(-1)^{b+1}(2a+b)!\,a!}{(2a)!(a+b)!\,4^{b+1}}.
```

When there are adjacent solutions $(a,b),(a+2,b-3)$, the second ratio
divided by the first is
$-4(j+a+2)(j-a)/((2a+3)(2a+1))$. Equality to 1 would force
$(2j+1)(2j+3)=0$ modulo $p$, impossible. If there is only one solution,
$j=2,3,4,5,7$ and the respective ratios are
$1/8,-1/2,-1/32,3/16,-1/16$. None is 1 for the allowed primes
$p\ge\max(11,2j+5)$. These are all cases since $a$ runs from its
least nonnegative parity representative through $\lfloor j/3\rfloor$
in steps of two. Therefore at least one coefficient in the difference
survives. This proves the fact.

By (4)–(5) of the level law, $g_j$ is a scalar multiple of $A_{2j+4}$.
Consequently for a minimizing $j$, dividing $B_j$ by a scalar of
valuation $j\kappa$ leaves a nonzero restriction modulo $p$ on $M=0$.

## 4. Passing a rational identity to the boundary

We give the details because substituting $M=0$ directly into (1) would
be invalid. Work over a finite extension with an element $\pi$ of
valuation $\kappa$. Further finite extensions will be allowed.
Let $\mathcal O$ be the valuation ring and $\varpi$ a uniformizer.
The scaling element $\pi$ need not be a uniformizer. Bars denote
reduction modulo $\varpi$. Write $B_j=\pi^j C_j$ with $C_j$ integral
polynomials. There is a unique formal solution

```math
\Psi(Z)=1+\sum_{j\ge2}C_j Z^j\Psi(Z)^{1-j}
       =\sum_{m\ge0}P_m(x,y,z)Z^m .
\tag{3}
```

Each $P_m$ is an integral polynomial by coefficient comparison.
At unit $M$, $Y=\Psi(\pi/M)$ by convergence and uniqueness in (1).

Suppose $Y$ agrees with a rational function $A/B$ on the positive
integer points of an open residue ball with $M$ a unit. Then
$B\Psi(\pi/M)=A$ in the completion of
$\mathcal O[x,y,z,1/M]$ for the valuation topology, after clearing scalar
denominators. To justify this, expand at an integer point in the ball.
The Taylor series vanishes by density and uniqueness of power series
on a smaller ball, one variable at a time. Taylor expansion is injective
on this completion. Indeed, after division by the first nonzero power
of the uniformizer, a nonzero element reduces to a nonzero rational
function regular at the center, whose formal Taylor series cannot vanish.
The same reasoning for a product of finitely many proposed identities
forces one identity, since the formal power series ring is a domain.

Choose a smooth residue point of $M=0$ at which a minimizing
$\overline C_j$ is nonzero, possible by Section 3 and homogeneity.
The quadratic form is nonsingular since its gradient matrix has
determinant 4. Lift the point to $a_0$ with $M(a_0)=0$ by the simple-root
Hensel lemma in one coordinate. Take a line $a_0+qv$ with integral
direction $v$ for which $M=qU(q)$, $U(0)$ a unit, and $B$ does not vanish
identically on the line. Such directions exist since transversality
is an open condition and a nonzero polynomial cannot vanish on an open set.

Restrict to this line and expand $1/U$ at zero. The identity holds
coefficient by coefficient in Laurent series modulo any power of the
uniformizer. Each truncation in valuation uses only finitely many
terms of (3). Now rescale $q=\pi t$. The scaled expression for $Y$ is

```math
\sum_{m\ge0} P_m(a_0+\pi tv)\,t^{-m}U(\pi t)^{-m}.
```

Its coefficient at $t^i$ is a convergent sum of integral terms of
valuation at least $(i+m)\kappa$ for $m\ge\max(0,-i)$. This also
justifies scaling the coefficient identities above, including at negative
indices. The scaled series reduces to
$y_0=\sum_{m\ge0}\overline P_m(\overline a_0)(\overline U(0)t)^{-m}$
in the field of Laurent series in $t^{-1}$, with constant term 1.
Rescale the exact coefficient identity before reducing it. Divide
the two scaled polynomials $A,B$ by the same scalar so both
are integral and at least one has nonzero reduction. The identity
$\overline B y_0=\overline A$ forces $\overline B\ne0$, so $y_0$ would be
rational in $t$.

## 5. Contradiction

Put $u_0=1/(\overline U(0)t y_0)$. Equation (3) reduces to

```math
1=\overline U(0)t u_0+\sum_{j\ge2}\overline C_j(\overline a_0)u_0^j.
```

This is a polynomial equation with constant nonzero leading coefficient
of degree at least two by Sections 2 and 3. A rational solution over
the residue field would be a polynomial in $t$ by the rational root
theorem. But $u_0$ begins with a nonzero multiple of $t^{-1}$.
This contradiction excludes a rational formula for $Y$ and therefore
for $\alpha$. For finitely many proposed root formulas, clear each
denominator in the product argument in Section 4. An identically zero
candidate can be discarded since $\alpha\ne0$.
