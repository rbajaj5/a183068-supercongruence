# A rank criterion for every lower coefficient at one box

**S5 · Audited proof draft.** Choose square roots of all nonzero roots of
the level polynomial. Suppose at least one chosen value is nonrational,
and a basis of these values modulo $\mathbb Q$ is algebraically
independent over the elementary field $E$. Then every coefficient
from index $m$ through $d-1$ has unbounded expression size. This
criterion allows repeated roots, rational squares and rational
affine relations among the chosen values.

> **RECTBOX-S5 and S5a.** We prove the implication and give a
> necessary rank defect for failure. We have **no proof of its
> hypotheses at an individual integer box** with $d>m$.
> [S5a](#4-s5a-independence-on-affine-arguments) concerns functions
> of one variable. It does not establish the arithmetic rank bound
> of Section 3. See the [exceptional-pair results](RectangularBoxExceptionalPairs.md)
> and the [audit](RectangularBoxExceptionsAudit.md).
> No priority claim is made.

## 1. Two different ranks

Fix $p\ge5$ and a primitive positive integer box $(x,y,z)$. Use
the [level law](RectangularBoxLevelLaw.md) with $r=d-m>0$ and write

```math
W(T)=\sum_{j=0}^d w_jT^j=T^m\prod_{i=1}^r(T-t_i^2).
```

Choose one sign for each $t_i\in\mathbb C_p$ and keep multiplicities.
All $t_i$ are nonzero and in the closed unit disc. Write $s$ for
the number of $t_i\notin\mathbb Q$, counting multiplicity. Here
rational means an ordinary rational number.

Choose $u_1,\ldots,u_q$ from the list $t_i$ whose classes form a
$\mathbb Q$-basis of the span of $t_i+\mathbb Q$ in
$\mathbb C_p/\mathbb Q$. Thus

```math
t_i=b_i+\sum_{h=1}^q a_{ih}u_h,\qquad b_i,a_{ih}\in\mathbb Q.
\tag{1}
```

Use the [elementary field](RectangularBoxElementaryValues.md#1-precise-expression-class)
$E\subset\mathbb C_p$ generated from the algebraic numbers by field
operations, algebraic closure, convergent exponential and logarithm
of units. Always

```math
\operatorname{trdeg}_E E(t_1,\ldots,t_r)
=\operatorname{trdeg}_E E(u_1,\ldots,u_q)\le q\le s.
```

The equality follows from (1) and the choice of a sublist. Changing
signs or the basis leaves these numbers unchanged. For coefficient
classes modulo $E$ we use $\mathbb C_p/E$ as an $E$-vector space.
The coefficients themselves lie in $\mathbb Q_p$, where the test
for elementary membership is membership in $E\cap\mathbb Q_p$.

## 2. Rational affine relations and symmetric functions

**Theorem S5.** Suppose $s>0$ and
$\operatorname{trdeg}_E E(u_1,\ldots,u_q)=q$. Then

```math
\begin{aligned}
w_j&\notin E &&(m\le j\lt d),\\
\dim_E\operatorname{span}_E\{w_j+E:m\le j\lt d\}&=s .
\end{aligned}
\tag{2}
```

In particular $C_p(w_j,n)\to\infty$ for every listed coefficient by
[U3](RectangularBoxElementaryValues.md#4-the-unbounded-criterion).
If $s=0$, all coefficients are rational.

**Proof.** Replace the $u_h$ in (1) by indeterminates $U_h$ and
write $L_i=\sum_h a_{ih}U_h$. Take the $s$ indices for which $L_i$
is nonzero. For $0\le j\le s$ write $P_j$ for the $j$th elementary
symmetric polynomial in the $s$ quantities $(b_i+L_i)^2$, with
$P_0=1$. Its homogeneous part of degree $2j$ is the $j$th elementary
symmetric polynomial in the $L_i^2$.

This homogeneous part is nonzero. Evaluate at a rational vector
avoiding the finitely many proper hyperplanes $L_i=0$, possible
since $\mathbb Q$ is infinite. Every $L_i^2$ there is a positive
rational number. This positivity uses only the ordinary order on
$\mathbb Q$. Thus $\deg P_j=2j$, and the distinct degrees give
linear independence of $1,P_1,\ldots,P_s$ over $E$. Evaluation at
$\mathbf u$ preserves this independence by the transcendence
degree hypothesis.

Let $c_a$ be the $a$th elementary symmetric function of the remaining
$r-s$ positive rational squares, with $c_0=1$ and $c_a=0$ outside
$0\le a\le r-s$. For $1\le k\le r$,

```math
(-1)^k w_{d-k}=\sum_{j=0}^{\min(k,s)}c_{k-j}P_j(\mathbf u).
\tag{3}
```

The last coefficient on the right is positive, since its index
$k-\min(k,s)$ lies between $0$ and $r-s$. Thus every expression
in (3) has nonzero class modulo $E$. For $k=1,\ldots,s$ the
transformation on these classes is triangular with diagonal $1$,
and the remaining classes lie in their span. This proves (2).

For instance, if $q=1$ and $s>0$, a single $t_i$ outside $E$
suffices for all of (2). Indeed (1) forces $u_1\notin E$, which
implies transcendence over the algebraically closed field $E$.

With two basis elements, merely excluding elementary roots would
leave room for cancellation. For example take $u\in\mathbb Z_p$
outside the countable field $E$ and $v^2=1-u^2$.
Then $u^2$ and $v^2$ are both outside
$E$ and $u,v$ are independent modulo $\mathbb Q$. Indeed $v=au+b$
with rational $a,b$ would give a quadratic equation for $u$ with
leading coefficient $1+a^2\ne0$. But the coefficient of $T$ in
$(T-u^2)(T-v^2)$ is $-1$. This polynomial only illustrates the
distinction between the two ranks. We make no claim that it occurs
at a box.

## 3. A necessary rank defect at the actual arguments

Use the [normalized even series](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms)
$f$ with $f(0)=f(1)=0$. For each positive integer $k$, add the signs
of all nonempty subset sums of $(x,y,z)$ equal to $k$, taking $+1$
for singles and the total and $-1$ for pairs. Denote this sum by
$\epsilon_k$, and let $K$ be its finite support. The total belongs
to $K$. The seven-term identity gives

```math
F(t)=\sum_{k\in K}\epsilon_k f(kt)=xyz(x+y+z)t^4G(t^2),
\qquad F(t_i)=0 .
```

For the basis sublist in Section 1 put

```math
\rho=\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
\{ f(ku_h)+E : 1\le h\le q,\ k\in K\}
```

in the additive quotient $\mathbb C_p/E$. Here the span is over
$\mathbb Q$. For each $h$ the equation $F(u_h)=0$ gives a nonzero
rational relation. These $q$ vectors of coefficients have disjoint
supports on the list indexed by $(h,k)$, so $\rho\le q(|K|-1)$.

**Consequence.** If any $w_j$ with $m\le j\lt d$ belongs to $E$,
one of the following holds.

1. All $t_i$ are rational. In particular $(-1)^r w_m$ is a nonzero
   rational square. Odd valuation or a nonsquare leading unit modulo
   $p$ rules out this case.
2. We have $q\ge1$ and for every basis sublist as above,

   ```math
   \boxed{\operatorname{trdeg}_E E(u_1,\ldots,u_q)+\rho
          \le q|K|-1.}
   \tag{4}
   ```

Indeed, in the second case S5 forces transcendence degree at most
$q-1$. Add the upper bound on $\rho$.

A **proposed sufficient condition**, only for a box with $s>0$ and
a basis sublist of its actual square roots, is

```math
\operatorname{trdeg}_E E(u_1,\ldots,u_q)+\rho\ge q|K|.
\tag{5}
```

This would give (2). It would require both maximal transcendence
degree and no additional rational relations modulo $E$ beyond the
$q$ displayed ones. We have no proof of (5). The maximal
transcendence degree alone suffices for S5. When $r=1$, even this
part with a nonrational $t_1$ requires proving $t_1\notin E$.
The [rational exclusions](RectangularBoxFixedValues.md) leave
open the possibility of a rational $t_1$ as well.

## 4. S5a. Independence on affine arguments

**Theorem S5a.** Put $C=\mathbb C_p$. Take finitely many nonzero
slopes $a_i\in C$ with $a_i/a_j\notin\mathbb Q$ for $i\ne j$.
For each slope take finitely many offsets $b_{i\ell}\in C$ distinct
modulo $\mathbb Q$ within that slope. Write
$U_{i\ell}(v)=a_i v+b_{i\ell}$. Work on a common disc of positive
radius where all $U_{i\ell}$ take values in the closed unit disc.
For each $(i,\ell)$ let $k$ range over any finite set of distinct
positive integers. The functions

```math
f(k U_{i\ell}(v))
```

and all their derivatives of every order are jointly algebraically
independent over $C(v)$, in the sense of every finite subfamily.

We first prove the assertion for $B(kU_{i\ell}(v))$, where
$B(u)=f'(u)/u$ is regular at zero. Use the
[rational shift](RectangularBoxMacMahonRecurrence.md#2-a-rational-first-difference)

```math
B(u+1)-B(u)=p^2\sum_{j=1}^{p-1}\frac1{pu+j}.
```

Shrink to a closed subdisc of positive radius if necessary. Every
shift used below preserves the disc. Algebraic relations of germs
extend there by analytic uniqueness after clearing denominators.

### One slope

For a single slope $a$ choose $M\ge0$ large enough that translation
by $\lambda=p^M/a$ preserves the disc. The increment of
$B(k(av+b))$ is the rational function

```math
R_{b,k}(v)=p^2\sum_{\substack{1\le j\lt p^{M+1}k\\p\nmid j}}
  \frac1{pk(av+b)+j}.
\tag{6}
```

This follows by telescoping $kp^M$ steps. The poles are simple with
residue $p/(ka)$. Different offsets have disjoint pole orbits modulo
$\lambda\mathbb Z$, since coinciding orbits would imply a rational
difference of offsets. Within one offset, subtract $-b/a$ from each
pole and multiply by $a$. The resulting numbers $-j/(pk)$ are in
the ordinary rational interval $(-p^M,0)$, where congruence modulo
$p^M\mathbb Z$ implies equality.

Consider any nontrivial constant linear combination of the $R_{b,k}$
and their derivatives. Among terms of highest derivative order,
choose an offset and the largest supported $k$ there. Its pole for
$j=1$ has no match at smaller $k$, and the highest pole order has
nonzero coefficient sum in that orbit. Such a rational function
cannot equal $H(v+\lambda)-H(v)$ with $H\in C(v)$, since the
principal-part coefficients of every fixed order telescope to zero
on each orbit.

For completeness, the [additive difference argument](RectangularBoxFullShift.md#3-algebraic-independence-of-all-translates)
applies to any finite list of the proposed functions and derivatives.
If a polynomial relation exists over $C(v)$, choose one with least
graded lexicographic leading monomial and make its leading coefficient
one. Translate by $\lambda$, replacing each variable by itself plus
its rational increment. Subtracting the original relation gives
zero as a polynomial by minimality. Its top homogeneous part before
subtraction therefore had periodic rational coefficients, hence
constant coefficients. Indeed finite poles cannot be periodic, and
periodic polynomials in characteristic zero are constant. Comparing
one degree lower gives a rational first difference equal to a
nontrivial constant linear combination of increments, by taking a
nonzero coefficient of the gradient of that top part. This contradicts
the orbit calculation.

### Several slopes

Induct on the number of slopes, allowing arbitrary finite offset and
multiplier lists as in the statement. Suppose a finite relation
involves the first slope and at least one other. Denote the finite
list of functions and derivatives for the first slope by $X$ and the
remaining list by $Y$. Take $\lambda=p^M/a_1$ as before and translate
by $n\lambda$ for nonnegative integers $n$. The list $X$ changes by
a rational vector. The translated relation is a **nonzero polynomial**
in $Y(v+n\lambda)$ over $C(v,X)$, since the translated list
$X(v+n\lambda)$ is algebraically independent over $C(v)$ by the
one-slope case.

For $i\ne1$ the new offsets are $b_{i\ell}+n\lambda a_i$.
Here $\lambda a_i\notin\mathbb Q$. For any two original offsets
of that slope, there is at most one integer difference $n-n'$
for which the corresponding new offsets differ by a rational number.
Indeed two such differences would make $\lambda a_i$ rational.
Choose the $n$ in an arithmetic progression whose step exceeds the
absolute values of all the finitely many forbidden nonzero
differences. At one and the same $n$ the original distinctness
modulo $\mathbb Q$ is preserved.

For any $L$ such translates, all $L|Y|$ entries are jointly
algebraically independent over $C(v)$ by induction. Yet each list
has a relation over the same field $C(v,X)$. Their joint
transcendence degree over $C(v)$ is at most
$|X|+L(|Y|-1)$, impossible for $L>|X|$. This proves the assertion
for the $B$-functions.

### Passing to the primitives

Write $H=f(kU_{i\ell}(v))$ for each of the $b$ functions in the
theorem. The identity

```math
B(kU_{i\ell}(v))=\frac{H'}{k^2 a_i U_{i\ell}(v)}
```

holds meromorphically. Thus the $H$ and their derivatives through
order $N$ have transcendence degree at least $bN$ over $C(v)$, by
the result for the $B$-functions through order $N-1$.

If a relation existed, take a minimal dependent finite subset and
a member $H^{(j)}$ of highest order in it. This member is algebraic
over the others. By separability its minimal equation has nonzero
derivative in this member at the given functions. Differentiating
the equation repeatedly expresses all later derivatives of this
$H$ through order $N$ using its derivatives through order $j$ and
the other functions through order $N$. At each differentiation
the coefficient of the newest derivative is that same nonzero
partial derivative. This gives the upper bound
$(b-1)(N+1)+j+1$, contradicting $bN$ for large $N$.

S5a proves independence with a varying parameter and treats all of
$C$ as constants. At the specific arguments of Section 3 we already
know $q$ relations $F(u_h)=0$. The functional theorem gives no bound
on additional relations there and no proof of (5).
