# When can the full coefficients of the box polynomial be elementary?

**The answer for formulas in the sides is exact.** On a primitive residue
ball of fixed degree and content, the whole polynomial admits finite elementary
formulas precisely when it is a power of $T$, including $1$. In every
other case even a single nonzero root cannot be given by such a formula.
With just one nonzero root counted with multiplicity, this settles
the only potentially nonzero coefficient below the leading term.

> **Audited proof draft · RECTBOX-E.** The criterion is unconditional.
> Its application to a prime with higher-order Wolstenholme cancellation
> is conditional. No such prime is exhibited. This is a theorem about
> functions of three varying sides. The [fixed-box note](RectangularBoxFixedValues.md)
> gives partial results for individual values. The [finite digit formulas](RectangularBoxCoefficients.md)
> apply at every precision. See the [audit and prior work](RectangularBoxElementaryAudit.md).
> No priority claim is made.

Run the [finite checks](../verification/related/verify_rectangular_box_elementary.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_elementary.py
```

## 1. Domain and statement

Fix a prime $p$. Divide the positive integer sides by their largest
common power of $p$ and call the resulting primitive triple $\xi=(x,y,z)$.
Use the [level law](RectangularBoxLevelLaw.md) and $v_p(p)=1$.
For $p\ge5$ it gives a restricted power series and its preparation on
the closed unit disc,

```math
G_\xi(T)=\sum_{j\ge0}g_j(\xi)T^j=p^\mu V_\xi(T)W_\xi(T),\qquad
\mu=\min_j v_p(g_j),\qquad d=\max\{j:v_p(g_j)=\mu\}.
```

Here $V_\xi$ is a unit, $W_\xi$ is monic over $\mathbb Z_p$ of degree
$d$, $\mu\le p-1$ and $d\le(p-5)/2$. All roots lie in the closed unit
disc of $\mathbb C_p$, the completed algebraic closure of $\mathbb Q_p$.
The [finite reduction modulo $p^p$](RectangularBoxLevelLaw.md#4-from-a-series-to-a-single-polynomial)
makes $\mu,d$ locally constant on primitive triples. The multiplicity
of zero is the same for every positive triple at this prime. Denote it
by $m$ (the index $j_*$ in the level law). Section 2 recalls why.

Take any nonempty product of open residue balls in $\mathbb Z_p^3$
consisting of primitive triples with fixed $\mu,d$. Test formulas on
the positive integer points of this product. These are dense.

**Meaning of elementary.** Allow constants from $\mathbb C_p$, the
coordinates, field operations, local algebraic branches, exponential
and logarithm, with finitely many compositions on analytic domains.
A formula uses fixed analytic branches locally on the ball under
consideration. One can always restrict to a smaller ball. We allow
even a finite list of tuples of such functions defined on a common
ball, with arbitrary choice of a tuple at each integer point.

**Theorem (RECTBOX-E).**

1. If $d=m$, then $W_\xi(T)=T^d$. Its coefficients are elementary.
2. If $d>m$, no such list gives all the coefficients of $W_\xi$.
   No such list gives even one nonzero root at each point, however
   the root is chosen. Either impossibility holds on every subball.

In fact the negative statements apply to functions whose local germs
lie in a field of meromorphic germs over $\mathbb C_p$ of **finite
ordinary transcendence degree**, stable under the coordinate partial
derivatives. We can include the coordinates. Finite composita preserve
this property. So do algebraic extensions in characteristic zero, by
implicit differentiation of the minimal polynomial in the field.
Adjoining an exponential or a logarithm of an element adds at most
one to the transcendence degree and the chain rule preserves stability.
This proves the inclusion of the elementary class.

**Individual coefficients.** If $d=m+1$ then
$W=T^m(T-\alpha)$, so $[T^m]W=-\alpha$ alone admits no such formula.
If $d>m+1$, at least one among the coefficients of $T^m$ through
$T^{d-1}$ must fail, since finite lists for each could be combined
by Cartesian product. The proof does not identify which ones.
The [subsequent R3 theorem](RectangularBoxIndividualFunctions.md)
settles this for every index from $m$ through $d-1$ as a function.

For a fixed prime a formula valid for all primitive boxes is therefore
possible exactly when every $W$ is $T^m$.
An arbitrary constant can encode a value at a **fixed** box. Questions
about expressing that number using, for example, only algebraic
constants and elementary operations remain separate. The theorem also
leaves unrestricted discrete algorithms and sums of input-dependent
length outside its scope.

At $p=2,3$ the level law gives $W=1$, $m=d=0$ and $\mu=2,4$ respectively.
For $p\ge5$ with $v_p(H_2)=1$ or $2$ one likewise has $W=1$, with
$\mu=4$ or $5$. This covers **every prime below $10^{11}$** by the
[published search](https://arxiv.org/pdf/2101.11157#page=4) and
[the two exceptional residues](RectangularBoxValuations.md#the-theorem).
A zero side gives counts equal to one and needs no normalization.

**How to certify the obstruction.** Compute $d$ and any desired
number of digits by the [finite coefficient formulas](RectangularBoxCoefficients.md).
A single nonzero digit of any coefficient below the leading term at
one box proves $d>m$ throughout its ball of fixed degree, since $m$
is independent of the box. If $d>m$, increasing the precision must
eventually find such a digit. For $d>0$ a run of zero digits in all
the lower coefficients alone cannot certify $W=T^d$.

## 2. One function and seven linear forms

For $p\ge5$ use the harmonic sums and even polynomials

```math
H_j=\sum_{i=1}^{p-1}i^{-j},\quad
c_k=-\frac{p^{2k}}k\sum_{i=1}^{p-1}\frac{p-i}{i^{2k}},\qquad
B_k(0)=0,\quad B_k(q+1)-2B_k(q)+B_k(q-1)=q^{2k}.
```

Put $f(q)=\sum_{k\ge1}c_k B_k(q)$. This is an even restricted power
series. Indeed $B_k(1)=0$ by the equation at zero and then $B_k(n)$
is integral for each nonnegative integer $n$. Newton interpolation in
the binomial basis gives $(2k+2)!B_k\in\mathbb Z[q]$ since the degree
is $2k+2$. The coefficient valuations of the summands are at least

```math
2k-v_p(k)-v_p((2k+2)!),
```

which tends to infinity. Thus shifts by integral elements and
differentiation are legitimate on the closed unit disc. An identity
of restricted series on any open subdisc extends over that disc of
radius one, by translation of the Taylor series. We use this also for
polynomial relations on the derivatives after clearing denominators.

Let $\ell_i$ run through the seven nonempty subset sums of three
coordinates. Give singles and the total sign $\epsilon_i=1$ and pairs
sign $-1$. Write $D(\xi)=xyz(x+y+z)$ and define

```math
\Phi(X,Y,Z)=\sum_{i=1}^7\epsilon_i f(\ell_i(X,Y,Z)),\qquad
A_n(\xi)=\frac{\sum_i\epsilon_i\ell_i(\xi)^n}{D(\xi)}
\quad(n\ge4\text{ even}).
```

Each $A_n$ extends as a polynomial across $D=0$, by divisibility by
all four distinct linear factors. The quadratic terms cancel. By the
[polynomial expansion of the level series](RectangularBoxLevelLaw.md#2-interpolate-the-dilation),

```math
\boxed{\Phi(t\xi)=D(\xi)t^4G_\xi(t^2)},\qquad
g_j(\xi)=A_{2j+4}(\xi)\gamma_j,\quad
\gamma_j=[q^{2j+4}]f(q).
\tag{1}
```

Indeed both sides agree termwise in $t$. The numerator of $A_n$
consists of exactly the multinomial terms involving all three sides.
Thus $A_n>0$ on positive triples, and $m=\min\{j:\gamma_j\ne0\}$
exists by the level bound. The unit factor in the preparation preserves
the order at zero, giving the stated multiplicity.

## 3. No algebraic differential equation for the outer function

We prove that $f$ satisfies no nonzero polynomial relation over
$\mathbb C_p(q)$ between finitely many of $f,f',f'',\ldots$, even
locally in the unit disc. The argument specializes the classical
additive shift criterion discussed in the [audit](RectangularBoxElementaryAudit.md).

Taking the centered second difference and differentiating gives

```math
f'(q+1)-2f'(q)+f'(q-1)=R(q),\qquad
R(q)=\sum_{i=1}^{p-1}(p-i)
\left(\frac1{q-i/p}+\frac1{q+i/p}\right).
\tag{2}
```

For each $i$ this follows by differentiating the series for
$\log(1-p^2q^2/i^2)$. The poles are outside the unit disc.

Assume a relation exists. After clearing denominators it holds
throughout the disc. The derivatives of $f$ then generate a field of
finite transcendence degree over $\mathbb C_p(q)$. Indeed take the
first dependent derivative and its minimal polynomial over the field
generated by its predecessors. Separability lets us solve for the next
derivative and then all higher ones. The same holds for the translate
by $-1$. Hence $h(q)=f'(q)-f'(q-1)$ also satisfies a relation, and
$h(q+1)=h(q)+R(q)$.

Fix $n$ for which a relation on $h,\ldots,h^{(n)}$ exists. Among the
nonzero relations in $\mathbb C_p(q)[Y_0,\ldots,Y_n]$ choose $P$ with
least leading monomial in graded lexicographic order and normalize its
leading coefficient to one. Write $\sigma a(q)=a(q+1)$. Then

```math
(\sigma P)(Y_0+R,\ldots,Y_n+R^{(n)})=P(Y_0,\ldots,Y_n)
```

as polynomials. The left side is another relation with the same
leading term, so a nonzero difference would contradict minimality.
In degree $e=\deg P\ge1$ this says the homogeneous part $P_e$ has
periodic rational coefficients. They are constants since a nonconstant
rational function in characteristic zero cannot have a nonzero
period, by its poles or its polynomial leading term. In degree $e-1$,

```math
P_{e-1}-\sigma P_{e-1}=\sum_{j=0}^n R^{(j)}\partial_{Y_j}P_e.
```

At least one coefficient on the right uses a nonzero vector of
constants $b_j$ because the gradient of $P_e$ is nonzero. We obtain
$a-\sigma a=\sum_j b_jR^{(j)}$ for a rational $a$.

At a fixed order of principal part, the coefficients of $a-\sigma a$
sum to zero along each orbit modulo $\mathbb Z$, by finite
telescoping. On the orbit of $i/p$ the poles of $R$ are $i/p$ and
$(i-p)/p$, with residues $p-i$ and $i$. For the largest $j$ with
$b_j\ne0$ the orbit sum at order $j+1$ on the right is
$(-1)^j j!\,b_j p\ne0$. This contradiction proves the claim.

## 4. Two directions excluded from the zero set

Use four entries $(X,Y,Z,-X-Y-Z)$ of sum zero. By evenness, $\Phi$
is the sum of $f$ on the four entries minus $f$ on one pair sum
for each of the three partitions into two pairs. This is symmetric.
Each two of the seven forms are independent. Their common kernel
in this three-dimensional space has, up to permutation and scaling,
one of just two directions,

```math
(0,0,1,-1),\qquad (1,1,-1,-1).
```

Two fixed singles, or a fixed single and a pair sum, fix two entries.
Two distinct pair partitions force the second direction.

**Line lemma.** At an integral point with all four entries nonzero,
$\Phi$ does not vanish identically on a short line in either of these
directions. Here integral means of absolute value at most one in
$\mathbb C_p$.

For the first direction write the entries as $(A,B,q,-q-A-B)$.
A local identity extends to the whole closed unit disc in $q$.
Differentiate and take the centered second difference of step one.
By (2) this gives the rational identity

```math
R(q+A+B)-R(q+A)-R(q+B)+R(q)=0.
```

The rational function $R(q+B)-R(q)$ would have period $A\ne0$.
It tends to zero at infinity and is nonzero because $B\ne0$ and
$R$ has no nonzero period. This is impossible.

For the second direction the entries can be written as
$(q+a,q-a,-q+b,-q-b)$ with $a,b$ integral since 2 is a unit.
The only varying pair term is $f(2q)$. The same operations give

```math
R(q+a)+R(q-a)+R(q+b)+R(q-b)
=2\big(R(2q+1)+2R(2q)+R(2q-1)\big).
\tag{3}
```

Indeed a second difference of step two is the sum of three consecutive
second differences with weights $1,2,1$. These are rational identities
if they hold on a disc, so compare at infinity. By (2),

```math
R(q)=A/q+B/q^3+O(q^{-5}),\quad
A=2\sum_{i=1}^{p-1}(p-i)=p(p-1),\quad
B=\frac{2}{p^2}\sum_{i=1}^{p-1}(p-i)i^2=\frac{p^2-1}{6}.
```

The coefficient of $q^{-3}$ on the left of (3) minus the right is
$3B+A(2a^2+2b^2-1/2)$. Its reduction modulo the maximal ideal is
$-1/2$ for $p\ge5$. This proves the lemma.

## 5. From a proposed formula to an analytic surface

Suppose $d>m$ and a finite list as in Section 1 works. For each entry
take the closure of the positive integer points where it works.
Their union covers the product ball. One closure contains a subball,
since a finite intersection of dense open subsets is dense. Thus one
entry works on a dense set of positive integer points of a smaller
ball. Restrict further so the functions are represented by convergent
series on a polydisc over $\mathbb C_p$. Here and below density refers
to the $\mathbb Q_p$ points. An analytic identity on an open product
of these points extends locally to the $\mathbb C_p$ polydisc by
one-variable uniqueness in each coordinate.

Work in the field generated by the coordinates, these functions and
all their partial derivatives over $\mathbb C_p$. It has finite
transcendence degree by hypothesis. This property persists on smaller
polydiscs within the same series domain, since the field consists of
quotients of analytic functions and restriction is injective.

In the coefficient case form the proposed monic polynomial over this
field. It is not $T^d$, by agreement on the dense set. Divide out its
maximal power of $T$ and take the squarefree part of the remaining
polynomial. This gives a nonconstant polynomial with nonzero constant
term and discriminant in the field. Choose a positive integer point
of agreement avoiding poles of the finitely many coefficients and
division identities and zeros of the constant term and discriminant.
Such a point exists by analytic uniqueness and density. A root at
that point is simple for the squarefree part, nonzero, and of absolute
value at most one since it is a root of $W$. By the analytic implicit
function theorem it extends to a local analytic root $\tau$ of the
proposed polynomial. This handles repeated roots of $W$ as well.
In the root case simply use the selected function as $\tau$ near a
point of agreement.

In both cases take a local analytic square root $t$ of $\tau$ and
shrink so $0\lt |t|\le1$. These algebraic extensions preserve finite
transcendence degree and stability under differentiation. On the dense
set of agreement $G_\xi(t^2)=0$, so by (1), continuity and uniqueness,

```math
\sum_{j=1}^7\epsilon_j f(L_j)=0,\qquad
L_j=\ell_j(X,Y,Z),\qquad (X,Y,Z)=t(\xi)\,\xi.
\tag{4}
```

The identity is analytic near a positive integer
center. No analytic dependence of the original preparation on $\xi$
is needed.

**Independence of every pair.** Write $u_j=\partial_y L_j$ and
$v_j=\partial_z L_j$. We claim that $u_i v_j-u_j v_i$ is a nonzero
germ for every $i\ne j$. To see this, fix $x$ at its central value.
The map from $(y,z)$ to $(X,Y,Z)$ has rank two locally because
$Y/X=y/x$ and $Z/X=z/x$. Its image is locally an analytic surface
in $\Phi=0$ by the inverse function theorem.

If one determinant vanished identically, the restriction of the
corresponding pair of linear forms to each tangent plane would have
rank at most one. Every tangent plane would therefore contain the
same line direction, their common kernel. This implies that the
surface contains a short line in that direction through its center.
Indeed choose coordinates making the surface a graph $w=F(u,v)$.
Tangency of a constant vector $(a,b,c)$ gives
$aF_u+bF_v=c$ everywhere locally. Hence
$F(u+sa,v+sb)=F(u,v)+sc$ for small $s$, by the Taylor series in
characteristic zero. At the center the four entries are integral
and nonzero, since $t\ne0$ and the sides are positive. This
contradicts the line lemma. In particular no $L_j$ is constant.

## 6. Seven equations for the sixth derivatives

Apply $\partial_y^{6-i}\partial_z^i$ to (4) for $i=0,\ldots,6$.
The coefficient of $f^{(6)}(L_j)$ in equation $i$ is

```math
\epsilon_j u_j^{6-i}v_j^i.
```

All remaining terms involve only derivatives of $L_j$ and values
$f^{(k)}(L_j)$ for $0\le k\le5$. The determinant of this matrix is

```math
\left(\prod_j\epsilon_j\right)
\prod_{j\lt k}(u_jv_k-u_kv_j).
```

This is the homogeneous Vandermonde identity, obtained by factoring
$u_j^6$ and using $v_j/u_j$, then extending as a polynomial identity.
By Section 5 it is nonzero in the field of germs. No pointwise
invertibility at the center is required.

Adjoin the 42 values with $k\le5$ to the field containing $t$.
The enlarged field has finite transcendence degree, and the system
puts every $f^{(6)}(L_j)$ in it too. It is now stable under all
coordinate derivatives by the chain rule. Dividing a derivative of
$f^{(k)}(L_j)$ by a nonzero corresponding partial derivative of $L_j$
shows inductively that it contains $f^{(k)}(L_j)$ for **every** $k$.

For any one $j$ this forces a nontrivial polynomial relation over
$\mathbb C_p$ on finitely many of those values. A nonconstant $L_j$
has a nonzero partial derivative somewhere nearby, so its image
contains an open disc by the one-variable inverse function theorem.
The relation gives a differential equation for $f$ on that disc,
contradicting Section 3. This proves the theorem.

## 7. A conditional consequence even if the constant term vanishes

Suppose $p\ge11$, $p^3\mid H_2$ and $v_p(H_4)=1$.
Then **some primitive residue ball has $d>m$**. In particular no finite
elementary system works for all boxes at such a prime.

Put $M=x^2+y^2+z^2+xy+yz+zx$. The [two-term expansion](RectangularBoxLevelLaw.md#5-what-a-higher-order-prime-would-change)
gives coefficientwise

```math
p^{-6}G_\xi(T)\equiv-\frac{3H_2}{2p^3}
 +\frac{(6-5MT)H_4}{4p}\pmod{p^2}.
```

By (1), $g_0$ is constant in the sides and $g_1=bM$ exactly, since
$A_4=12$ and $A_6=30M$. The congruence gives $v_p(b)=6$.
Where $M$ is a unit we have $d=1$. If $g_0\ne0$, then $m=0$ and the
single unknown coefficient is non-elementary on every such ball.
This strengthens the [rational obstruction](RectangularBoxRationalObstruction.md).

If $g_0=0$, then $m=1$ and the unit region has $W=T$. Instead set
$z=1$ and use

```math
M=(x+(y+1)/2)^2+\tfrac34(y+1/3)^2+\tfrac23.
```

Modulo $p$, the squares and the set $-2/3-(3/4)\{\text{squares}\}$
each have $(p+1)/2$ elements, so they intersect. The two new
coordinates are independent. At a zero they cannot both vanish, so
some partial derivative in $x,y$ is a unit. Lift that coordinate
by Hensel's lemma to obtain $p^p\mid M$ and take positive integer
representatives. Now $v_p(g_1)\ge p+6$ while $\mu\le p-1$ and
$g_0=0$. Hence $d\ge2>m$ on a neighborhood, as claimed.

For deeper cancellation in $H_4$ the local criterion of Section 1
still applies. This argument makes no assertion that such a region
must then exist.
