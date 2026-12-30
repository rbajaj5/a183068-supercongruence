# Counting integer boxes where a short expression can succeed

**Theorem R4 · Audited proof draft.** Fix $p\ge5$, a positive integer first
side $x$, and a primitive residue ball $B\subset\mathbb Z_p^2$ for
the other sides $(y,z)$ with fixed $\mu,d$ and $d>m$ as in
[R3](RectangularBoxIndividualFunctions.md). Fix a positive size
bound $s$. For each positive integer $N$ and each precision $n\ge1$,
the number of positive integer pairs in $B$ with $y,z\le N$ at which
**some** $w_j$, $m\le j\lt d$, agrees to $n$ digits with **some**
expression of size at most $s$ is

```math
\boxed{\displaystyle O_{p,x,B,s}\big(N+N^2p^{-n/D}\big)}
\tag{1}
```

for an integer $D\ge1$ depending only on the fixed data. This also
holds if the expressions can read $x,y,z$ directly at a cost of
**one node each**, with as many repeated reads as the budget allows.
Equality of a full value with such an expression is possible at
most $O_{p,x,B,s}(N)$ times. The same estimate counts pairs at which
one of the coefficients vanishes, since 0 is a one-node expression.

> This [full-shift result](RectangularBoxFullShift.md) uses R3.
> It concerns integer pairs with growing height. The constants can
> depend on the size budget. The estimate allows individual exceptions,
> even at arbitrarily large heights. It gives no conclusion about any
> prescribed pair. See the [audit](RectangularBoxFullShiftAudit.md).
> The [exceptional-pair analysis](RectangularBoxExceptionalPairs.md)
> classifies polynomial contributions to the exact count and gives
> a subpower bound for a single nonzero root in the original grammar.
> No priority claim is made.

The original size $C_p(w,n)$ allows only 0 and 1 as leaves. In
particular (1) bounds the number of pairs where
$\min_{m\le j\lt d} C_p(w_j,n)\le s$. For every $n(N)\to\infty$ and
every **fixed** $s$, the fraction of such pairs tends to zero,
since $B$ contains a positive proportion of the integer square.
This statement concerns the whole list of coefficients at once.

## 1. Analytic equations for a finite list

Use the [term grammar and monic output polynomials](RectangularBoxElementaryValues.md#2-a-polynomial-for-every-term)
with the three extra leaves allowed. There are finitely many trees
through size $s$. Write $P_\tau(Y)$ for the polynomial whose roots
are all outputs, including multiplicities. An empty output gives 1.
On sufficiently small closed residue balls its coefficients are
analytic in $(y,z)$ over $\mathbb Q_p$.

To see this, start with linear polynomials at the leaves. Addition,
subtraction, multiplication and root gates use finite determinants
in the child coefficients. For exponential and logarithm the normalized
matrix series converge in the restricted-series norm after shrinking
the ball so the integral coefficients of the input polynomials have
norm at most 1. This is possible by continuity of the constant term
and decay of every rescaled nonconstant term.

At inverse and division gates with child polynomial $P$ of degree
$b$, prepare $Y^bP(1/Y)$ and $P(pY)$ respectively. Each has a
nonzero coefficient at the center, the former from its constant 1
and the latter from the leading $p^b$. On a sufficiently small ball,
normalization by the central content leaves integral series with
fixed nonzero reduction independent of the parameters. The monic
lift in [R3, Section 1](RectangularBoxIndividualFunctions.md#1-the-analytic-family-and-its-roots)
therefore works in the two parameters. It keeps exactly the roots
on the closed unit disc. This proves the assertion without choosing
branches at discriminant zeros. Empty children can be handled by
returning 1 throughout their local ball.

For each term and index define the locally analytic function

```math
J_{\tau,j}(y,z)=P_\tau(w_j(y,z)).
```

A matching output forces $v_p(J_{\tau,j})\ge n$ since all other
factors are integral. Exact agreement forces $J_{\tau,j}=0$.
This only uses the necessary direction of the test, so repeated
roots do not cause an error.

**None of these functions is identically zero on a subball.**
Indeed, on a further nonempty subball the output polynomials of all
the subterms split into analytic branches over $\mathbb C_p$.
For each polynomial pass to its squarefree part over the field of
meromorphic functions and avoid poles and discriminant zeros as in
R3. There are only finitely many subterms. The implicit function
theorem applies to the reduced factors and multiplicities are
retained. The possible gate decisions on branches are locally
constant after shrinking, by the open and closed valuation conditions
for inverse and division. This also follows by taking all candidate
branches allowed at the center and comparing the polynomial products
on the nearby $\mathbb Q_p$ points, then using analytic uniqueness.

Over this smaller ball the coefficients of $P_\tau$ belong to
a differential field of finite ordinary transcendence degree over
$\mathbb C_p$ containing $y,z$. Indeed each branch is obtained by
the allowed operations on earlier branches. Algebraic extensions
preserve stability under both derivatives by separability.
Exponentials and logarithms use the analytic chain rule. Only
finitely many adjunctions are needed, and $x$ is a constant.
An identity $P_\tau(w_j)=0$ would contradict R3 since $P_\tau$
is monic. This proves the assertion.

## 2. Counting along integer lines

Fix one such function $J$ and a center $(a,b)\in B$. Its Taylor
series has a nonzero lowest homogeneous part $H_q$ of total degree
$q\ge0$. Choose an ordinary integer $h$ with $H_q(1,h)\ne0$. In the
coordinates

```math
(y,z)=(a,b)+p^k(u,hu+v),\qquad u,v\in\mathbb Z_p,
```

choose $k\ge0$ large enough to stay in the domain of convergence
and make all terms of total degree above $q$ have norm strictly
less than $|p^{kq} H_q(1,h)|_p$. This is possible by rescaling a
convergent series. For each fixed $v$ the coefficient of $u^q$
therefore has order $e=v_p(p^{kq} H_q(1,h))$. All higher coefficients
in $u$ have strictly larger order.

The content on this slice is at most $e$, and its prepared degree
is at most $q$. For $n>e$ a slice of degree zero, in particular
every slice when $q=0$, has no point with $v_p(J)\ge n$. For positive
degree any such point lies within $p^{-(n-e)/q}$ of one of at most
$q$ roots. This follows from the valuation of the product of the monic
linear factors. The unit factor has constant norm one after normalization. Each root
ball intersecting $\mathbb Z_p$ is contained there in one residue
class modulo $p^{\lceil(n-e)/q\rceil}$ by the ultrametric inequality.

Among the specified integer points there are $O_h(N)$ possible
integers $z-hy$, each fixing $v$. On each line a root ball accounts
for at most $1+Np^{-(n-e)/q}$ possible integers $y$, since $y=a+p^ku$.
Thus the line count gives (1) on this chart with $D=\max(1,q)$.
When $n\le e$ enlarge the constant to cover the trivial $N^2$
bound. Exact zeros give at most $q$ points per line.

The change of coordinates has unimodular linear part before
rescaling. These charts are open neighborhoods covering the compact
ball. Take a finite subcover for each function and then the maximum
of the finitely many $D$ over charts, indices and terms. Summing
the estimates proves (1).

## 3. Scope

For $p=2,3$ the genuine polynomial is 1. Zero sides give constant
count 1. If $d=m$ there is no index in the assertion. This proof
does not require exhibiting a prime with $d>m$. Its estimates give
no uniformity as $s$ increases. Even a single exceptional integer
pair that survives all precisions for one size is compatible with
(1). Excluding that possibility is the fixed-box problem.
