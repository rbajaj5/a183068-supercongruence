# A fixed nonzero root cannot persist along a line

**Theorem S2 · Audited proof draft.** Let $p\ge5$, $x\in\mathbb Z_p$
with $x\ne0$, and $0\lt |t|_p\le1$ in $\mathbb C_p$. In the
closed unit bidisc over $\mathbb C_p$ the function

```math
(y,z)\longmapsto G_{x,y,z}(t^2)
```

does not vanish on an open piece of **any** affine line. In
particular, for fixed $x$ a nonzero root of the
[level polynomial](RectangularBoxLevelLaw.md) occurs at only
finitely many points of any one line in a primitive residue ball.
When $d=m+1$, this applies to each constant value of $w_m$ at
positive integer boxes, since $W=T^m(T+w_m)$ and $w_m\ne0$ there.

> **RECTBOX-S2 · Structural follow-on.** The
> [earlier line lemma](RectangularBoxElementaryBarrier.md#4-two-directions-excluded-from-the-zero-set)
> treated two types of directions. The present proof allows
> arbitrary slopes in $\mathbb C_p$ and vertical lines. See the
> [counting application](RectangularBoxExceptionalPairs.md) and
> [audit and sources](RectangularBoxExceptionsAudit.md).
> A single lower coefficient when $d-m>1$ need not determine
> any root. The theorem leaves open elementary membership at
> a given box. No priority claim is made.

## 1. The line identity

Write $D(x,y,z)=xyz(x+y+z)$. By the
[seven-term identity](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms),

```math
\Phi(tx,ty,tz)=D(x,y,z)t^4G_{x,y,z}(t^2).
\tag{1}
```

Here $\Phi$ is the sum of the restricted series $f$ on the seven
nonempty subset sums, with signs $+1$ for singles and the total,
$-1$ for pairs. The identity holds also where $D=0$, by the
polynomial extension defining the coefficients of $G$.

First suppose the line is not contained in $D=0$. Center the
putative identity at a point off $D=0$. In the scaled coordinates
$(tx,ty,tz)$ write the line as

```math
(X,Y+bq,Z+cq),\qquad XYZ(X+Y+Z)\ne0.
```

Rescale the parameter so $b,c$ are integral in $\mathbb C_p$ and
at least one is a unit. The identity $\Phi=0$ holds for small $q$
and therefore on the closed unit disc by uniqueness of restricted
series. Write the seven arguments as $a_i+n_iq$, their signs as
$\epsilon_i$, and $I=\{i:n_i\ne0\}$. The quadratic terms in
$\Phi$ cancel for all triples, so

```math
\sum_{i\in I}\epsilon_i n_i^2
=\sum_{i\in I}\epsilon_i a_i n_i=0,\qquad
\sum_{i\in I}\epsilon_i a_i^2=-\sum_{i\notin I}\epsilon_i a_i^2.
\tag{2}
```

The sum of signs on $I$ is zero. Indeed the moving forms occur in
pairs with slopes $b,c,b+c$, each pair having opposite signs.
In the four possible cases the last sum in (2), including the
minus sign, is

```math
\sum_{i\in I}\epsilon_i a_i^2=
\begin{cases}
-X^2 & bc(b+c)\ne0,\\
2XY  & b=0,\\
2XZ  & c=0,\\
-2X(X+Y+Z) & b+c=0.
\end{cases}
\tag{3}
```

All four expressions are nonzero. We show that a line identity
would force this same sum to vanish.

## 2. Giving each slope its own shift

For a step $h$ write
$\delta_h^2 g(u)=g(u+h)-2g(u)+g(u-h)$. The
[centered difference](RectangularBoxElementaryBarrier.md#3-no-algebraic-differential-equation-for-the-outer-function)
is rational,

```math
\delta_1^2 f'(u)=R(u)=\sum_{j=1}^{p-1}(p-j)
\left(\frac1{u-j/p}+\frac1{u+j/p}\right)
=\frac A u+\frac B{u^3}+O(u^{-5}),
\quad A=p(p-1),\quad B=\frac{p^2-1}{6}.
```

All expansions at infinity here are formal expansions of rational
functions. For an integer $k\ge1$, telescoping gives

```math
\delta_k^2 f'(u)=\sum_{|j|\lt k}(k-|j|)R(u+j)
=k^2\left(\frac A u+\frac{B+A(k^2-1)/6}{u^3}+O(u^{-5})\right).
\tag{4}
```

The weights have sum $k^2$, second moment $k^2(k^2-1)/6$ and
vanishing odd moments.

For each $i\in I$ take $k_i$ a positive integer large enough in
$p$-adic valuation that $h_i=k_i/n_i$ is integral. Differentiate
$\Phi=0$ in $q$, then apply the product of the commuting operators
$\delta_{h_i}^2$ in $q$, one factor per index. All shifts preserve
the disc. In term $i$ use its own shift first. This gives

```math
\sum_{i\in I}\epsilon_i
\left(\prod_{j\in I\setminus\{i\}}\delta_{h_j}^2\right)P_i(q)=0,
\qquad
P_i(q)=n_i(\delta_{k_i}^2 f')(a_i+n_iq).
\tag{5}
```

By (4) these are rational functions. Thus (5) holds as a rational
identity since it holds on the disc. This step needs no common
shift making all the $n_i h$ integers.

## 3. The surviving Laurent coefficient

On $q^{-1}\mathbb C_p[[q^{-1}]]$, put $\partial=d/dq$. Formal
translation gives

```math
\delta_h^2=h^2\partial^2 U_h,\qquad
U_h=\sum_{r\ge0}\frac{2h^{2r}\partial^{2r}}{(2r+2)!}
=1+\frac{h^2}{12}\partial^2+\cdots .
```

The series in $\partial$ act coefficientwise by finite sums since
differentiation raises the order in $q^{-1}$. All $U_h$ commute
and are invertible there, and $\partial$ is injective. Factoring
$\left(\prod_{j\in I}h_j^2 U_{h_j}\right)\partial^{2(|I|-1)}$
out of (5) therefore gives

```math
\sum_{i\in I}\epsilon_i U_{h_i}^{-1}\big(P_i/h_i^2\big)=0.
\tag{6}
```

By (4), using $k_i=n_i h_i$,

```math
\frac{P_i}{h_i^2}
=\frac{A n_i^2}{q}-\frac{A a_i n_i}{q^2}
 +\frac{A a_i^2+B+A(k_i^2-1)/6}{q^3}+O(q^{-4}).
```

Applying $U_{h_i}^{-1}$ subtracts $A k_i^2/6$ from the coefficient
of $q^{-3}$ by the term $-h_i^2\partial^2/12$. Thus that coefficient
in (6) is $A\sum_{i\in I}\epsilon_i a_i^2$, since the common
constant $B-A/6$ cancels. This contradicts (3).

## 4. Lines in the divisor and the finite intersection claim

It remains to treat lines contained in $D=0$. For fixed $x\ne0$
these are $y=0$, $z=0$ and $x+y+z=0$. The expression $\Phi$ is
symmetric in the four signed entries $X,Y,Z,-X-Y-Z$ by evenness
of $f$, and $D$ is minus the product of the four unscaled entries.
Consequently $G(t^2)$ has this symmetry too, by cancellation as
an analytic identity. We can take $y=0$.

If $G(t^2)$ vanished along this line, differentiation of (1) in
$y$ at $y=0$ and division by $t\ne0$ would give

```math
f'(X+u)-f'(X)-f'(u)+f'(0)=0,\qquad X=tx,\quad u=tz.
```

This holds initially on an open disc in $u$, hence on the unit disc.
Applying $\delta_1^2$ gives $R(u+X)=R(u)$, impossible since a
rational function with a nonempty finite pole set cannot have a
nonzero period in characteristic zero.

The intersection of a line with the closed unit bidisc, when
nonempty, is parametrized by a closed unit disc by choosing a
direction of maximum norm one. The restriction of $G(t^2)$ is a
nonzero restricted series there and has only finitely many zeros
by preparation. At primitive triples in $\mathbb Z_p^3$, $W(t^2)=0$ is equivalent to
$G(t^2)=0$. Any prescribed nonzero root in the disc has a square
root $t$ as above. For $p=2,3$ the level polynomial is $1$.

## 5. Finite checks

Run the [exact checker](../verification/related/verify_rectangular_box_root_lines.py)
at the repository root with Python 3.10 or later and assertions enabled.

```sh
python3 verification/related/verify_rectangular_box_root_lines.py
```

It computes pole residues from the rational first difference of
$f'(u)/u$, checks (4) for $1\le k\le2p$ at $p=5,7,11,13$, and
expands the product of shifts in (5) directly through its first
surviving order. At three centers per prime and all nonzero
directions $(b,c)\in\{-5,\ldots,5\}^2$, the 1,440 line checks
cover all four cases of (3). There are also 12 zero-coordinate
boundary tests. These checks test the algebra without assuming
the existence of a nonconstant $W$.
