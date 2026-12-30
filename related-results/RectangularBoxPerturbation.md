# What the valuation law and finite samples leave undetermined

**Theorem · RECTBOX-U6.** For a fixed box, if the prepared polynomial
has a nonzero root, one can change **one** eligible coefficient to
any sufficiently close $p$-adic integer while preserving the entire
sequence of level valuations, any prescribed finite set of count
samples in the series identity, and any prescribed initial Taylor
coefficients. The change to the series is a polynomial of arbitrarily
small norm. All the other prepared coefficients stay exactly fixed.

> **Audited proof draft · limitation of the data.** These are
> **modified series**. In general they violate the exact MacMahon
> recurrence. The theorem does not vary the value of a coefficient
> of the true series, prove that a nonzero root exists or rule out
> a proof using the full recurrence. It explains what a pointwise
> proof has to distinguish. See [elementary values](RectangularBoxElementaryValues.md)
> and the [audit and sources](RectangularBoxExpressionAudit.md).
> No priority claim is made.

Run the [synthetic checks](../verification/related/verify_rectangular_box_perturbation.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_perturbation.py
```

## 1. Exact perturbation at a fixed box

Use the [level law](RectangularBoxLevelLaw.md) and write

```math
G(T)=p^\mu V(T)T^m Q(T),\qquad W(T)=T^m Q(T),\qquad Q(0)\ne0.
```

Here $V$ is a restricted integral unit and $Q$ is monic over
$\mathbb Z_p$ of degree $r=d-m>0$. The lower indices we can change
are $m\le j\lt d$. The other indices are fixed by monicity and order at
zero. The argument works for any such series at any prime provided
$Q(p^{2s})\ne0$ for every integer $s\ge0$. For a genuine box this
follows from positivity of the count difference. At 2 and 3 the
actual polynomial is 1 so no index qualifies.

Fix a desired precision $M\ge1$, an integer $J\ge0$ and a finite
list of nonzero samples $a\in\mathbb Z_p$ with $Q(a)\ne0$. Repeated
samples allow derivatives to be fixed too. For instance at $a=i^2$
with $i$ a positive integer the true sample satisfies

```math
D i^4 G(i^2)=\log_p\left(P(pi)/P(i)^p\right),
```

where $P(i)$ is the plane partition count at $i$ times the primitive
sides and $D=xyz(x+y+z)$. The right side is nonzero by the paired
product. Define

```math
L(T)=T^J\prod_a(T-a),\quad H(T)=p^\mu V(T)Q(T).
```

Choose any sufficiently close monic $Q_*$ of the same degree.
For example change just $[T^{j-m}]Q$. In the algebra
$\mathbb Q_p[T]/(Q_*)$ take the representative $C$ of degree $\lt r$
given by

```math
C=-L^{-1}H\bmod Q_*,\qquad G_*(T)=G(T)+T^m L(T)C(T).
\tag{1}
```

This formula is well defined. The determinant of multiplication by
$L$ is nonzero at $Q$ by coprimality and stays nonzero near it.
Remainders of restricted series are continuous functions of the
coefficients of the monic integral divisor. Indeed each monomial
has integral remainder and the tails converge uniformly, so it
suffices to check polynomials. Equivalently one can divide the
series by taking the termwise monic quotients and remainders,
both bounded in coefficient norm. Thus $C$ tends to zero as $Q_*$
tends to $Q$, even for a repeated root or a nonunit determinant.

Shrink the neighborhood so $Q_*(0)\ne0$, $Q_*\equiv Q\bmod p^M$
and $C\equiv0\bmod p^{\mu+M}$. The new series has the same
content and preparation degree by reduction after normalization.
By construction it is divisible by $T^m Q_*$ in the restricted
series ring. The quotient after normalization reduces to the same
nonzero constant as the old unit, since $Q_*\equiv Q\bmod p$.
Hence its prepared polynomial is exactly $T^m Q_*$. Formula (1)
preserves the coefficients through degree $m+J-1$ and all indicated
samples. It changes only a finite block of Taylor coefficients.

Finally, $Q$ has no zero on the compact set
$\{0\}\cup\{p^{2s}:s\ge0\}$. Thus $|Q|_p$ has a strictly positive
minimum there. Choose $Q_*$ closer than this minimum in coefficient
norm. At every level, simultaneously,

```math
v_p(G_*(p^{2s}))=\mu+2sm+v_p(Q(p^{2s}))=v_p(G(p^{2s})).
```

In particular the entire right side of the level valuation formula
is unchanged with the same input count and shape data. This proves
the theorem.

## 2. Two different arithmetic outcomes

The admissible range of the single changed coefficient contains
a whole residue ball. An ordinary integer in that ball gives an
elementary value. [Proposition U4](RectangularBoxElementaryValues.md#5-how-large-can-the-minimum-get)
also gives a computable non-elementary value there, with minimum
expression size growing at least linearly. For an originally nonzero
coefficient the ball can avoid zero. These two outcomes can share
an arbitrarily long digit prefix.

**Effective version.** Supply $m$ as well as $G$ and its preparation
modulo each $p^k$ as finite polynomials, or equivalently with effective
tail bounds. Under these hypotheses an admissible neighborhood can be
computed for computable samples with the stated nonvanishing. Digits
of $W$ alone need not determine $m$ at any prescribed precision.
In (1) the determinant of multiplication by $L$ is a
polynomial in the divisor coefficients over $\mathbb Z_p$. Compute
its finite valuation $b$ at $Q$. A change divisible by $p^h$ with
$h>b$ keeps that valuation. The adjugate is integral, and the remainder
of $H$ is that of $p^\mu V(Q-Q_*)$, so $h\ge b+M$ ensures the
required precision of $C$. For the levels, compute $u=v_p(Q(0))$.
When $2s>u$ the order is $u$. Compute the remaining finitely many
orders and take $h$ larger than their maximum and $u$.

Consequently, in this larger class the undecidability in
[Theorem U5](RectangularBoxElementaryValues.md#6-why-no-general-stopping-rule-follows)
holds even with fixed sample and valuation data. One can start
unconditionally with $G=T+1$ at any prime, take any fixed finite
list of positive integer squares and vary the constant coefficient
of its prepared polynomial by (1) using the uniformly computable
family in U5. The starting
series here is synthetic. No undecidability for genuine boxes follows.

## 3. Keeping the functional obstruction

Suppose now that the starting series really comes from a positive
primitive integer box $\xi$ and $p\ge5$, still under $d>m$.
Even the [functional non-elementarity argument](RectangularBoxElementaryBarrier.md)
can survive the change. In the notation of that proof, put
$\Delta_j=[T^j](G_*-G)$ and change the common outer function by

```math
f_*(q)=f(q)+\sum_j
\frac{\Delta_j}{A_{2j+4}(\xi)}(q^{2j+4}-q^2).
\tag{2}
```

This is a finite sum over a fixed range and the denominators are
nonzero positive integers. The quadratic terms leave the seven-term
sum unchanged and preserve the normalization at 1. The modified
seven-term identity produces exactly $G_*$ at $\xi$.

For any other positive primitive box $\eta$ the coefficient change
is $\Delta_j A_{2j+4}(\eta)/A_{2j+4}(\xi)$. The numerators
$A_{2j+4}(\eta)$ are integral. Since $\mu(\eta)\le p-1$ uniformly,
we may make all changes vanish modulo $p^{\mu(\eta)+M}$ at once.
The content, degree and prepared digits through precision $M$ are
then unchanged for every box by the monic lift. The order at zero
stays $m$ by the common scalar factorization and positivity of $A_n$.
Only the chosen box is required to keep all level valuations and
the specified exact samples.

The proof in RECTBOX-E uses two properties of $f$ after establishing
the seven-term identity.

1. Differential transcendence survives the addition of a polynomial,
   by substituting back in any putative differential equation.
2. The line lemma still holds. The rational second difference of
   $f'$ has changed by a polynomial. In each of the two excluded
   directions the old rational obstruction is nonzero and tends
   to zero at infinity, by [the line calculation](RectangularBoxElementaryBarrier.md#4-two-directions-excluded-from-the-zero-set).
   Adding a polynomial cannot cancel it identically.

The rest of the argument uses only those properties, the factorization
and local constancy of the degree and content. Thus the uniform
obstruction on the ball still holds even if the chosen individual
coefficient has been made an ordinary integer.

**Exactly what changed.** Except for a zero perturbation, the
second-difference law for $f$ is changed by a nonzero polynomial.
Indeed the kernel of a centered second difference on polynomials
consists of affine functions, and (2) adds a nonzero even polynomial
of degree at least four. The exact odd zeta identities fail at the
changed indices. The full sequence of exact MacMahon samples cannot
be held fixed, either. The difference polynomial in (1) would then
have infinitely many roots. Neither modified series is evidence
about the actual unknown numerical value beyond the stated limits
of these proof methods.

## 4. A separate caution about algebraic independence

In the class of general restricted series, even algebraic independence
of **all** Taylor coefficients from index $m$ onward over the
elementary field $E$ does not force any non-elementary lower
coefficient of the prepared polynomial.

Fix any $Q\in\mathbb Z_p[T]$ as above. The field generated by $E$
and the finitely many coefficients of $Q$ is countable by the
finite-expression description and algebraic closure. Choose $v_0$
in $1+p\mathbb Z_p$ and successively $v_i$ in $p^i\mathbb Z_p$ for
$i\ge1$, each transcendental over the field generated by that
countable field and the earlier choices. This is possible since
each ball is uncountable. Then $V(T)=\sum_i v_iT^i$ is a restricted
unit. For $G=p^\mu T^m QV$ the map from $v_0,\ldots,v_k$ to
$g_m,\ldots,g_{m+k}$ is triangular with nonzero diagonal
$p^\mu Q(0)$. Thus every such list is algebraically independent
over $E$ even if all coefficients of $Q$ are rational. This separate
example makes no computability or MacMahon claim about the $v_i$.
