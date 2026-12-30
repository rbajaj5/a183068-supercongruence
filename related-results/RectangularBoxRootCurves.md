# A fixed nonzero root occurs only finitely often on any algebraic curve

**Theorem S3 · Audited proof draft.** Fix $p\ge5$, $0\ne x\in\mathbb Z_p$
and $t\in\mathbb C_p$ with $0\lt |t|_p\le1$. The zero set of
$G_{x,y,z}(t^2)$ in the closed unit bidisc over $\mathbb C_p$ has
**finite intersection with every algebraic plane curve** over
$\mathbb C_p$. In particular it contains no open arc of such a curve.

At primitive triples in $\mathbb Z_p^3$, $G(t^2)=0$ is equivalent to $W(t^2)=0$ by the
[level law](RectangularBoxLevelLaw.md). This proves finiteness on
each prescribed algebraic curve for a prescribed nonzero root of
$W$. When $d=m+1$, the unique nonzero root is $-w_m$ at positive
integer boxes. In higher degree a single coefficient need not
determine a root.

> **RECTBOX-S3 · Structural follow-on.** This uses
> [S2 for lines](RectangularBoxRootLines.md) and the
> [Volkenborn calculation for P1](RectangularBoxFixedValues.md#2-the-first-nonzero-coefficient-and-odd-zeta-values).
> See the [counting application](RectangularBoxExceptionalPairs.md)
> and [audit and sources](RectangularBoxExceptionsAudit.md).
> Finiteness on every curve allows a match at a prescribed box.
> No priority claim is made.

The proof uses two exact residue identities. The first controls
which of six arguments can take values in $\mathbb Z_p^\times$.
The second gives an integer identity involving their least residues
modulo $p^n$. Varying the points on a nonlinear curve contradicts
that identity.

## 1. A local relation among six integrals

Put $K=\mathbb C_p$. Take a nonlinear irreducible plane curve over
$K$ and let $C$ be its smooth projective normalization. Use the
following rational functions on $C$ and constant $c$.

```math
 c=-ptx,\qquad Y=-pty,\qquad Z=-ptz,\qquad U=Y+Z .
```

Every nontrivial linear combination of $Y,Z$ is nonconstant.
In particular $D=d/dY$ is a derivation of $K(C)$ with constants
$K$, and $DZ$ is nonconstant. Indeed a rational function with
zero differential is constant in characteristic zero.

Suppose the zero set contains an open analytic arc of the curve.
We can work on a disc on the normalization away from the finitely
many singular, critical or pole exceptions. The
[seven-term formula](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms)
gives $\Phi(tx,ty,tz)=xyz(x+y+z)t^4 G_{x,y,z}(t^2)=0$ there.
Write $q_i$ for the six nonconstant scaled arguments, with signs
$\epsilon_i$ in the indicated order.

```math
 (q_i)=(Y,Y+c,Z,Z+c,U,U+c),\qquad
 (\epsilon_i)=(+1,-1,+1,-1,-1,+1).
 \tag{1}
```

The seventh scaled argument is the constant $c$ of sign $+1$.
In particular $\sum_i\epsilon_i q_i^2=-c^2$.

For $|u|_p\lt1$ define
$H(u)=\int_{\mathbb Z_p^\times}\log_p(s-u)\,ds$.
The integral is Volkenborn integration with normalization
$p^{-N}\sum_{0\le s\lt p^N,\ p\nmid s}$ in the limit.
The derivation of [P1](RectangularBoxFixedValues.md#derivation-of-1)
gives $f'(v)=p^2vH(-pv)+\ell v$ for $|v|_p\le1$, with a constant
$\ell$. Indeed its block average $B_N(v)$ is $p$ times the
normalized sum defining $H(-pv)$, and $f'(v)-pv\lim_N B_N(v)$
is linear by oddness and the centered second difference there.
Differentiating the sum of $f(-q_i/p)$ with signs (1) kills the
linear correction by the quadratic identity. Thus on our disc

```math
 \sum_i a_i H(q_i)=0,\qquad a_i=\epsilon_i q_iDq_i.
 \tag{2}
```

## 2. Continuing the differentials and certain primitives

Write $S=\mathbb Z_p^\times$ as a compact set of classical points
of the Berkovich affine line over $K$. The differential

```math
 \omega(u)=\left(\int_S\frac{ds}{u-s}\right)du
 \tag{3}
```

is analytic on the complement of $S$ in that line. On $|u|_p\lt1$
it equals $dH(u)$ by differentiation. Here and below a Volkenborn
integral of an analytic family is computed locally by uniformly
convergent series. We give the details because this integral is
not a bounded measure on all continuous functions.

On a compact affinoid neighborhood disjoint from $S$ the quantities
$|u-s|_p$ are bounded below by a common positive constant for
$s\in S$, by continuity and compactness. Split $S$ into residue
classes $r+p^b\mathbb Z_p$, with $0\le r\lt p^b$, taking $p^{-b}$
strictly smaller than that bound. The class integral is $p^{-b}$
times the integral after substituting $s=r+p^bv$. Expand the kernel
geometrically in $v$. The moments $\int_{\mathbb Z_p}v^j\,dv$
and their finite averages have $p$-adic norm at most $j+1$.
Indeed expand $v^j$ in the binomial basis with integer coefficients
and use the average $\binom{M-1}{k}/(k+1)$ of $\binom{v}{k}$
for $0\le v\lt M$. Each such average has a limit as $M=p^N$
tends to zero $p$-adically. The geometric decay therefore gives
uniform convergence on the affinoid, including convergence of
the finite averages. The same argument works for the logarithm
on smaller closed discs of $|u|_p\lt1$ by its power series on
unit residue classes. It also allows continuous Laurent coefficient
extraction on closed subannuli to commute with these integrals.

Let $\omega_i=q_i^*\omega$. Delete from $C^{\rm an}$ the preimages
$q_i^{-1}(S)$, the poles of the $q_i$ and the critical points of
the maps, and allow finitely many additional classical points to
be deleted below. Each $q_i$ is nonconstant and finite as a map
to the projective line, so the inverse image of a classical point
consists only of classical points. All the deleted sets are compact.
The remaining open domain is connected. To see this, take a
semistable skeleton of the smooth proper curve. It is a connected
finite graph consisting of nonclassical points. The other components
are open balls attached to it at single points. A surviving point
can be joined to the graph along the path in its ball, whose interior
contains no classical point. See
[Baker, Payne and Rabinoff, Lemma 3.4 and Proposition 3.9](https://sites.lsa.umich.edu/sdpayne/wp-content/uploads/sites/1450/2025/08/StructureOfNonarchimedeanCurves.pdf#page=10)
and [the proof of their Theorem 4.22](https://sites.lsa.umich.edu/sdpayne/wp-content/uploads/sites/1450/2025/08/StructureOfNonarchimedeanCurves.pdf#page=20).

We use analytic uniqueness on this connected smooth domain.
Locally one can take connected strict affinoid neighborhoods in
the smooth curve. Their algebras are one-dimensional regular
domains, so the zeros of a nonzero analytic function on each
are finite. Indeed strict affinoid algebras are Noetherian and
their maximal ideals are classical over $K$. At a classical point
the completed local ring of the smooth curve is a one-variable
formal power series ring. One may take the neighborhoods by
bounding coordinates on an affine chart and imposing upper and
lower bounds on regular functions, since $|K^\times|$ is dense.
The auxiliary coordinates for these inequalities can be eliminated
in the completed local ring. Regularity at the maximal ideals
follows, and the finitely many irreducible components are disjoint.
This gives the domain assertion on a connected component and
propagates a zero identity across the connected open domain.
For the affinoid facts see
[Temkin, Facts 3.1.2.1 and 3.1.2.3 and Section 3.2](https://arxiv.org/pdf/1010.2235#page=11).

Choose a $K$-basis $A_1,\ldots,A_r$ from the $a_i$ for their
span in $K(C)$, and write $a_i=\sum_j b_{ji}A_j$ with
$b_{ji}\in K$. On the original disc put
$J_j=\sum_i b_{ji}H(q_i)$. Then

```math
 \sum_j A_jJ_j=0,\qquad dJ_j=\sum_i b_{ji}\omega_i .
 \tag{4}
```

Both identities hold for single-valued analytic $J_j$ throughout
the remaining domain after deleting finitely many more points.
In fact, differentiate the first identity by $D$ through order
$r-1$. Move all terms containing positive derivatives of $J_j$
to the right. Those derivatives are already defined everywhere
on the domain by (3) and the second identity. The coefficient
matrix on the left is $(D^k A_j)_{0\le k\lt r,\,1\le j\le r}$.
Its determinant is nonzero. The Wronskian criterion here follows
by induction, dividing all functions by the first and reducing
to the derivatives of the other ratios. A constant dependence
among those derivatives would give a dependence among the
original functions since the constants of $D$ are $K$.
Remove poles of the coefficients and zeros and poles of the
determinant. Cramer's rule supplies the desired global functions,
agreeing on a smaller initial disc. Both identities (4) then
follow by analytic uniqueness. This step only continues certain
linear combinations of primitives. It does not require a global
logarithm on an annulus.

## 3. Two residue identities on shrinking annuli

Take any classical point $P$ outside the finite exceptional set,
allowing $P$ in the deleted inverse images of $S$. Use the local
coordinate $h=Y-Y(P)$ and put $u_i=q_i(P)$, $\lambda_i=Dq_i(P)$.
All $\lambda_i$ are nonzero. We call $i$ active if $u_i\in S$.
In a sufficiently small disc, inactive maps avoid $S$ and each
active map is an analytic isomorphism of discs scaling distances
by $|\lambda_i|_p$. This follows by shrinking until the linear
term strictly dominates all higher terms.

Choose $\rho>0$ small and distinct from all
$p^{-n}/|\lambda_i|_p$ for active $i$ and positive integers $n$.
A thin open annulus about $|h|_p=\rho$ then lies in our domain.
For active $i$ let

```math
 E_i=\{s\in S:|s-u_i|_p\lt|\lambda_i|_p\rho\}
     =u_i+p^{n_i}\mathbb Z_p,\qquad r_i=p^{-n_i}.
```

For inactive $i$ take $E_i=\varnothing$, $r_i=0$. Notice that
$r_i$ is a rational number, the Volkenborn integral of $1$ on
$E_i$. For any polynomial $L$ we have the Laurent residue formula

```math
 \operatorname{res}_h L(q_i)\omega_i=\int_{E_i} L(s)\,ds .
 \tag{5}
```

Here the residue is the coefficient of $h^{-1}dh$ on the annulus.
For each $s\in S$, the differential $L(q_i)dq_i/(q_i-s)$
has a single simple kernel pole inside the circle if $s\in E_i$.
The residue is $L(s)$, including zero when the numerator cancels
the pole. To see the Laurent calculation, subtract
$L(s)dh/(h-h_s)$ at the unique simple preimage $h_s$. The difference
is regular on the disc through the annulus. If $s\notin E_i$ the
original differential is regular there. On a closed subannulus
the class expansion in Section 2 justifies integrating the Laurent
coefficient. This also follows by first taking the finite averages
in (3), then using their uniform convergence there.

Taking residues in the second identity of (4) gives
$\sum_i b_{ji}r_i=0$ for every $j$, since the derivative of a
Laurent series has zero residue. Multiplying by $A_j$, summing
and using $a_i=\epsilon_i q_i Dq_i$ gives the first obstruction,

```math
 \boxed{\displaystyle \sum_i \epsilon_i r_i\,d(q_i^2)=0
         \quad\text{in }\Omega_{K(C)/K}.}
 \tag{6}
```

This is an identity of rational differentials on the entire curve,
even though its weights were computed at just one point.

For the second obstruction, choose $B_j\in K(C)$ with $DB_j=A_j$
and $B_j(P)=0$. Indeed $A_j$ is one of the $a_i$, so use
$\epsilon_i(q_i^2-u_i^2)/2$ for the corresponding index. Then

```math
 2\sum_j b_{ji}B_j=\epsilon_i(q_i^2-u_i^2)
```

by differentiation and the value at $P$. The two identities in
(4) now show that $\sum_i\epsilon_i(q_i^2-u_i^2)\omega_i$
is the exact differential $2\,d(\sum_j B_jJ_j)$ on the annulus.
Thus (5) gives the exact second obstruction

```math
 \boxed{\displaystyle \sum_i\epsilon_i
              \int_{E_i}(s^2-u_i^2)\,ds=0 .}
 \tag{7}
```

In particular no estimate of an infinite tail of negative
Laurent coefficients of a primitive is needed.

## 4. The case $c\notin\mathbb Q_p$

Take a point $P$ as above with $Y(P)\in S$. There are infinitely
many choices since $Y$ is nonconstant on the projective curve.
At most one member of each pair in (1) is active since their
difference is $c$. At least one index other than $Y$ must be
active by (6) since $d(Y^2)\ne0$. The active forms belong to

```math
 Y,\qquad V=Z+\delta c,\qquad Y+V
```

for some $\delta\in\{0,1\}$. If both of the last two pairs have
active members, their shifts agree because the difference of
their values minus $Y(P)$ is in $\mathbb Q_p$.

By (6) a nonzero homogeneous quadratic in $Y,V$ is constant
on the curve. It is nonzero as a polynomial since the three
squares $Y^2,V^2,(Y+V)^2$ are linearly independent in the
polynomial ring. The curve must be an irreducible conic given
by this polynomial minus its constant value, since the curve is
nonlinear and irreducible. The quadratic part is nonsingular.
Otherwise it would be a multiple of a square and subtracting
a constant would give a reducible polynomial over $K$. Thus the
conic has a unique center, the point where its gradient vanishes.
That center has $Y$-coordinate zero.

Next choose a point with $(Y+c)(P)\in S$. This time the active
forms belong to $Y+c,V',(Y+c)+V'$ with $V'=Z+\delta' c$ and
$\delta'\in\{-1,0,1\}$. Indeed an active $Z+\beta c$ requires
$\delta'=\beta$, and an active $U+\gamma c$ requires
$\delta'=\gamma-1$. If both occur, subtracting their values and
the active $Y+c$ shows these requirements agree. As before one
of them must occur. This gives the same conic a center with
$Y$-coordinate $-c$, an impossibility. Thus a nonlinear arc
is excluded when $c\notin\mathbb Q_p$.

## 5. The case $c\in\mathbb Q_p$

Now $c\in p\mathbb Z_p$ is nonzero. At every eligible point $P$
with $Y(P)\in S$ the two members of each pair are simultaneously
active or inactive. Their derivatives coincide and they have the
same weights in (6). Calling the three weights $r_Y,r_Z,r_U$,
equation (6) after division by $2c$ is

```math
 (r_U-r_Y)dY+(r_U-r_Z)dZ=0 .
```

Since $DZ$ is nonconstant, all three weights are equal. In
particular all six arguments are active. For **each** sufficiently
large $n$ choose $\rho$ strictly between $p^{-n}$ and $p^{-n+1}$
and avoiding the forbidden radii in Section 3. As $\lambda_Y=1$,
all the $E_i$ then equal $u_i+p^n\mathbb Z_p$ individually.

### An integer equation

Write $M=p^n$ and $[u]_n$ for the representative of $u\bmod M$
in $\{0,\ldots,M-1\}$. Put $F_M(a)=a(a-M)$. The first two
Volkenborn moments on $\mathbb Z_p$ are $-1/2$ and $1/6$,
by averaging $v,v^2$ on the integers from $0$ to $p^N-1$.
Consequently, substituting $s=[u]_n+Mv$ gives

```math
 M\int_{u+M\mathbb Z_p}(s^2-u^2)\,ds
 =F_M([u]_n)+M^2/6-u^2 .
```

By (1) the six signs sum to zero and the signed sum of the
$u_i^2$ is $-c^2$. Equation (7) therefore says

```math
 \sum_i\epsilon_i F_M([u_i]_n)=-c^2 .
 \tag{8}
```

In particular $c^2$ must be an ordinary integer, in the fixed
embedding of $\mathbb Z$ in $\mathbb Q_p$.

Write $a=[Y(P)]_n$, $b=[Z(P)]_n$, $v=[U(P)]_n$, and $k=[c]_n$.
For large $n$, $1\le k\lt M$. Define the four carries by

```math
 v=a+b-Me,\qquad
 d_Y=\mathbf1_{a+k\ge M},\quad d_Z=\mathbf1_{b+k\ge M},
 \quad d_U=\mathbf1_{v+k\ge M}.
```

Here $e$ is zero or one. The left side of (8) equals

```math
 -k^2+Mk-2Mke
 +2M\big(d_Y(a+k-M)+d_Z(b+k-M)-d_U(v+k-M)\big).
 \tag{9}
```

Indeed $F_M(r)-F_M(r+k-Md)=-2kr-k^2+Mk+2Md(r+k-M)$
when $d=\mathbf1_{r+k\ge M}$. Add the differences for $a,b$
and subtract that for $v$.

### Forcing equal carries

Choose 17 eligible points over $Y(P)\in S$ such that, for each
$(A,B)\in\{-1,0,1\}^2\setminus\{(0,0)\}$, their values of
$AY+BZ$ are pairwise distinct. This is possible by induction
since each of these rational functions is nonconstant and has
finite fibers. There are only finitely many selected points,
so (8) holds at all of them for every sufficiently large $n$.
Their values of each $AY+BZ$ remain distinct modulo $M$ for
all such $n$ after increasing the threshold. These values are
in $\mathbb Z_p$ since all six arguments are active.

At each such $n$, two points share the four bits
$(e,d_Y,d_Z,d_U)$. Subtracting their equations (8) using (9)
and dividing by $2M$ gives equality of the corresponding
ordinary integers

```math
 (d_Y-d_U)a+(d_Z-d_U)b .
```

Reduction modulo $M$ and the choice of points force
$d_Y=d_Z=d_U=d$. For that pair of points (8) and (9) give

```math
 c^2=
 \begin{cases}
 k(k-M) & e=d,\\
 k(k+M) & (e,d)=(1,0),\\
 (M-k)(2M-k) & (e,d)=(0,1).
 \end{cases}
 \tag{10}
```

Each right side has ordinary absolute value at least $M-1$,
since $1\le k\lt M$. This contradicts the fixed integer $c^2$
as $n$ grows. It excludes the remaining nonlinear arcs.

## 6. Finiteness and scope

[S2](RectangularBoxRootLines.md) handles every affine line,
including $y=0$, $z=0$ and $x+y+z=0$ where the identity with
$\Phi$ alone would be vacuous. For a nonlinear irreducible
component take the inverse image of the closed unit bidisc in
its normalization. This is a strict affinoid domain by finiteness
of normalization over the affine curve. Equivalently one can
adjoin finitely many integral generators to the coordinates
of the affine curve and bound their norms using their monic
equations on the bidisc. It has finitely many connected
components. On each nonempty component the restricted series
$G(t^2)$ is nonzero as a function, since an identity there
would give a local arc at a smooth classical point. The affinoid
argument in Section 2 makes its zero set finite on each component.
Projecting down and taking the finite union over irreducible
components proves S3.

This result is for nonzero roots. It does not address the forced
zeros of the coefficients below $m$ or the leading coefficient.
For $p=2,3$ the prepared polynomial at a genuine positive box is
$1$. No prime with $d>m$ is assumed or supplied.

## 7. Reproduction

At the repository root run the
[exact checker](../verification/related/verify_rectangular_box_root_curves.py)
with Python 3.10 or later and assertions enabled.

```sh
python3 verification/related/verify_rectangular_box_root_curves.py
```

It tests 324 primitive identities with polynomial arguments,
11 possible patterns for the two centers, 684 finite averages,
133,880 carry identities and 360 choices of parameters on sets
of 17 points. These include all three cases of (10).
The checks concern the finite algebra. Analytic continuation,
residue extraction and the existence of 17 generic points use
the proof above.
