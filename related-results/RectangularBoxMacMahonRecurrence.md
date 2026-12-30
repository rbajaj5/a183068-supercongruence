# Can the exact MacMahon recurrence force unbounded expression size?

**Partial answer · RECTBOX-M.** The recurrence determines every digit
of every coefficient. We reduce the proposed growth to a nonvanishing
test using a rational first difference, finite sums and the output
polynomial of each proposed expression. **We have no proof that every
expression eventually fails.** Even one coefficient in degree one
would require a new pointwise argument. The
[full rational shift](RectangularBoxFullShift.md) gives further
rigidity, an integer counting bound and a rational simple-root theorem.

> **Audited proof draft · structural follow-on.** M1–M6 are
> unconditional. The growth assertion in Section 5 is open. See the
> [audit and prior work](RectangularBoxRecurrenceAudit.md).
> No priority claim is made.

The recurrence does give restrictions on possible zeros, including
cases beyond the [previous pointwise tests](RectangularBoxFixedValues.md).

* [M3](RectangularBoxRationalDilations.md) excludes two families of
  rational dilations, including $1/4$ and $1/6$ of the unit cube.
* [M4](RectangularBoxRootTranslates.md) gives at most four distinct
  zeros of the dilation function per coset modulo $\mathbb Z$.
  Three force algebraicity. At most one positive half-integer can
  be a zero.
* [M5](RectangularBoxBoundedDenominators.md) gives only finitely many
  positive rational triples in $\mathbb Z_p^3$ with bounded denominators
  at which the MacMahon logarithm vanishes, for each fixed prime $p\ge5$.

[M6](#6-a-limitation-of-the-pole-argument) shows why the pole sums and
every level valuation together still leave a gap. A modified recurrence
with those same data has prepared factor $T-1/4$ at 7.

Run the [calculator](../verification/related/rectangular_box_recurrence.py)
and [checker](../verification/related/verify_rectangular_box_recurrence.py)
at the repository root with Python 3.10 or later. The first five inputs
are the three positive sides, prime and digits. The optional pair
specifies a coefficient index starting at zero and a term size limit.

```sh
python3 verification/related/rectangular_box_recurrence.py 1 1 18 11 8 --test 0 4
python3 verification/related/verify_rectangular_box_recurrence.py
```

Use small inputs. The sums include every unit residue in each block of
length $pk$. The example returns $\mu=4$, $W=1$. The leading coefficient
is elementary at every prime.

## 1. What would have to grow?

Strip the largest common power of the prime $p$ from the positive
integer sides to obtain $\xi=(x,y,z)$. Put $S=x+y+z$, $D=xyzS$.
Sum over the seven nonempty subset sums $k$ with multiplicity.
The sign $\epsilon_k$ is positive for the singles and total, negative
for pairs. In particular $\sum_k\epsilon_k k^2=0$.

For $p\ge5$, on the closed unit disc $\mathcal O$ of $\mathbb C_p$,
the [seven-term identity](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms)
and [level law](RectangularBoxLevelLaw.md) give

```math
F(t)=\sum_k\epsilon_k f(kt)=Dt^4G(t^2),\qquad
G=p^\mu V W,\quad W(T)=\sum_{j=0}^d w_j T^j.
```

Here $f$ is even and restricted with $f(0)=0$, $V$ is a restricted
integral unit, $W$ is monic over $\mathbb Z_p$, $\mu\le p-1$ and
$d\le(p-5)/2$. At positive integers $t$, $F(t)$ is the $p$-adic
logarithm of $P(pt\xi)/P(t\xi)^p$ for the MacMahon count $P$.

A target is an **actual nonzero** $w_j$ with $0\le j\lt d$.
Any zero coefficient and $w_d=1$ have size one. At $p=2,3$ the
earlier theorem gives $W=1$ with $\mu=2,4$ respectively. A zero side
gives the constant count 1, outside this normalization. For $p\ge5$
a target could exist only if $\sum_{i=1}^{p-1}i^{-2}\equiv0\bmod p^3$
by the [valuation theorem](RectangularBoxValuations.md#the-theorem).
No such prime is supplied here.

Use the [precise expression class](RectangularBoxElementaryValues.md#1-precise-expression-class).
The field $E\subset\mathbb C_p$ is generated from algebraic numbers by
field operations, algebraic extensions, convergent exponentials and
logarithms of units. $C_p(w,n)$ is the least tree size with some
output in $w+p^n\mathcal O$. All outputs are integral. The
[unbounded criterion](RectangularBoxElementaryValues.md#4-the-unbounded-criterion)
says that $C_p(w,n)\to\infty$ exactly when $w\notin E$.

## 2. A rational first difference

**Theorem M1.** Put $A(t)=F'(t)/t$ with its removable value $A(0)=0$.
Then

```math
\boxed{\Delta A(t)=A(t+1)-A(t)=R(t)
=\sum_k\epsilon_k(pk)^2
  \sum_{\substack{1\le a\lt pk\\p\nmid a}}\frac{1}{pkt+a}.}
\tag{1}
```

This equation and $A(0)=0$ determine $A$ uniquely among restricted
series. With $F(0)=0$ they therefore fix $G$ and $W$ uniquely.
In particular no nonzero [polynomial perturbation](RectangularBoxPerturbation.md)
of $G$ preserves (1).

For the proof use the
[centered recurrence](RectangularBoxFixedValues.md#2-the-first-nonzero-coefficient-and-odd-zeta-values)

```math
\delta^2f(q)=f(q+1)-2f(q)+f(q-1)
=\sum_{i=1}^{p-1}(p-i)\log_p(1-p^2q^2/i^2).
```

Put $B(q)=f'(q)/q$, regular by evenness, and
$r(q)=p^2\sum_{i=1}^{p-1}(pq+i)^{-1}$.
Differentiating gives

```math
\delta^2 f'(q)=
\sum_{i=1}^{p-1}(p-i)\left(\frac1{q-i/p}+\frac1{q+i/p}\right)
=(q+1)r(q)-(q-1)r(q-1).
```

For the last equality expand the numerators and reindex $i\mapsto p-i$
in the second sum. Hence $J=\Delta B-r$ satisfies
$(q+1)J(q)-(q-1)J(q-1)=0$. At $q=1$ this gives $J(1)=0$.
Induction gives vanishing on every positive integer, hence identically
by accumulation at zero. Telescope $k$ steps in
$A(t)=\sum_k\epsilon_k k^2 B(kt)$ to get (1).
Two solutions agreeing at zero agree on the nonnegative integers
and thus as restricted series. This proves uniqueness.

## 3. What the poles prove

All finite poles of $R$ lie strictly between $-1$ and $0$.
The pole at $-1/(pS)$ is simple with residue $pS$, since only the
total contributes there. In particular its integer translates meet
no other pole of $R$.

**M1a.** For each fixed box, both $A$ and $F$ are differentially
transcendental over $\mathbb C_p(t)$. This means that no nonzero
polynomial over that field vanishes on the function and finitely
many of its derivatives.

Here are the details of the [additive shift argument](RectangularBoxElementaryBarrier.md#3-no-algebraic-differential-equation-for-the-outer-function).
If a relation on $A,A',\ldots,A^{(s)}$ exists, choose one with
least graded lexicographic leading monomial for this $s$, scaled to
leading coefficient one. Shift its coefficients by $t\mapsto t+1$
and substitute $Y_i+R^{(i)}(t)$ for $Y_i$. The new relation has the
same leading term, hence equals the old one by subtraction and
minimality. Its top homogeneous part $H$ has periodic rational
coefficients, hence constants by finiteness of the pole set and
characteristic zero. Comparing one degree lower shows that each
coefficient of $\sum_i R^{(i)}\partial_i H$ is a rational first
difference. Some coefficient is a linear combination with nonzero
constant vector since $H$ has positive degree. The largest derivative
present in that combination contributes a unique highest-order pole
in the orbit of $-1/(pS)$. This is impossible for a first difference,
whose principal-part coefficients of each order sum to zero over
each orbit by telescoping. Thus $A$ is differentially transcendental,
and so is $F$, since differential algebraicity passes to $F'/t$.

**M1b.** For $t\in\mathcal O\setminus E$ and $N$ distinct integers
$n_i$, the classes of $A(t+n_i)$ modulo $E$ have rational rank at
least $N-1$. Indeed every nonzero sum
$J(X)=\sum_j b_j R(X+j)$ with finitely supported rational weights
is nonconstant by disjoint pole intervals. Thus $J(t)\in E$ would
force $t$ algebraic over $E$, a contradiction. Any nontrivial
combination of $A(t+n_i)$ whose weights sum to zero telescopes
to such a sum by (1), since its Laurent polynomial of weights is
divisible by $X-1$. So the sum of the weights is injective on the
space of relations modulo $E$, proving the bound.

For $t\in\mathbb Z_p$ we also have a quantitative version for $R$.
For constants $K\ge1,c\ge0$ depending on the fixed data and all
sufficiently large $n$,

```math
C_p(R(t),n)\le K(1+C_p(t,n)),\qquad
C_p(t,n-c)\le K(1+C_p(R(t),n)).
\tag{2}
```

The forward inequality follows by evaluating (1) on a matching
branch. Every denominator is a unit throughout the disc. The reverse
is immediate for $t\in E$. Otherwise write $R=N/B$ over the integers
with $B$ a unit throughout the disc, and take $y=R(t)$. Both $t,y$
are transcendental over $\mathbb Q$. The polynomial $P_y=N-yB$ has
full degree $M=\max(\deg N,\deg B)$ with leading coefficient $L(y)$,
and $t$ is a simple root since $R'$ is nonzero and rational. Put
$c=v_p(P_y'(t))$, $h=v_p(L(y))$. For an output $y'$ agreeing to
$n>\max(2c,h)$ digits, $P_{y'}(t)$ has order at least $n$, the
derivative still has order $c$ and $L(y')$ has order $h$. Hensel's
lemma in the finite extension of $\mathbb Q_p$ containing $y'$ gives
a root $t'$ within $p^{n-c}\mathcal O$ of $t$. Use the monic polynomial

```math
p^{hM} P_{y'}(X/p^h)/L(y').
```

In degree $i\lt M$ multiply the original coefficient by
$p^{h(M-i-1)}$ and divide by the unit $L(y')/p^h$. These are
integral operations in the expression grammar. A root node (or
negation for $M=1$) includes $p^h t'$, followed by $h$ divisions
by $p$. Repeated subtrees may all choose the same branch. The
number of copies and other operations is fixed, proving (2).

Taking $t=w_j$ transfers the growth question to $R(w_j)$ exactly.
The rank statement **assumes** $t\notin E$. Applying it without
that hypothesis would assume the desired conclusion.

## 4. From the rational first difference to the polynomial

**Theorem M2.** Equations (3)–(6) below recover the entire $W\bmod p^n$
from (1) for every $n\ge1$. They do not require roots, $p$-adic
zeta values or box counts as inputs.

Write $(t)_{\underline i}=t(t-1)\cdots(t-i+1)$. By finite differences,

```math
\begin{aligned}
A(t)&=\sum_{i\ge1}\rho_i(t)_{\underline i},\\
\rho_i&=\frac{\Delta^{i-1}R(0)}{i!}
=\frac{(-1)^{i-1}}i
  \sum_k\epsilon_k(pk)^{i+1}
  \sum_{\substack{1\le a\lt pk\\p\nmid a}}
  \frac1{\prod_{b=0}^{i-1}(a+bpk)} .
\end{aligned}
\tag{3}
```

Indeed the $(i-1)$st difference of $1/(a+pkt)$ at zero is
$(-pk)^{i-1}(i-1)!$ divided by that product, by induction.
Since $v_p(\rho_i)\ge i+1-v_p(i)$, the series converges in the
restricted-series norm. It agrees at all nonnegative integers by
the binomial theorem for the shift operator $1+\Delta$, proving (3)
on the disc.

For $G(T)=\sum_j g_jT^j$,

```math
g_j=\frac{[t^{2j+2}]A(t)}{D(2j+4)}.
\tag{4}
```

To compute $G\bmod p^N$, use $M=2(N+v_p(D))$. A contribution from
$i\ge 2j+2$ has valuation at least

```math
i+1-2\lfloor\log_p(i+2)\rfloor-v_p(D)
\ \ge\ (i+1)/2-v_p(D).
```

Here $4a\le 5^a-1$ for $a\ge0$ integral. Thus indices $i>M$ can
be omitted and one need only use $2j+2\le M$. Compute $A$ with
$N+v_p(D)+\lfloor\log_p(M+2)\rfloor$ digits before the division.
In (3) cancel the $p$-part of $i$ against $(pk)^{i+1}$ before
reducing. All remaining denominators are units.

Take $N=p$ or increase precision until a nonzero coefficient of $G$
is visible. Then $\mu$ is the least coefficient order, and $d$ the
largest index attaining it. Now take $N\ge\mu+n$ and work with
$H=p^{-\mu}G\bmod p^n$. Its coefficient $H_d$ is a unit.

### Negative Laurent coefficients

In the ring of formal Laurent series in $T^{-1}$ over
$\mathbb Z/p^n\mathbb Z$, put

```math
1+L=H/(H_dT^d),\qquad h=\max(0,\deg H-d).
```

The constant term of $L$ vanishes and every positive power has
coefficient divisible by $p$. For $1\le\ell\le d$ compute

```math
S_\ell=[T^{-\ell}]\left(
 T L'\sum_{a=0}^{(n-1)(h+1)+\ell-1}(-L)^a
\right).
\tag{5}
```

In a surviving product of $a+1$ monomials of $L$ or $TL'$ there
are at most $n-1$ positive exponents. Its exponent is therefore
at most $(n-1)(h+1)-(a+1)$. This proves the truncation and justifies
the geometric expansion at infinity even when $h>0$.

We have $TL'/(1+L)=TH'/H-d$. In $H=VW\bmod p^n$, both $V$ and
its inverse reduce to polynomials, so $TV'/V$ has no negative
powers. At infinity $TW'/W=\sum_\alpha T/(T-\alpha)$, with roots
counted with multiplicity. Expand first over an extension of
$\mathbb Q_p$ containing the roots and then reduce the integral sums.
Thus (5) gives the power sums of $W$. Newton's identities yield

```math
e_0=1,\qquad
e_k=-\frac1k\sum_{\ell=1}^k S_\ell e_{k-\ell},\qquad
w_{d-k}\equiv e_k\pmod {p^n}\quad(1\le k\le d).
\tag{6}
```

Equivalently compare coefficients in the product of $W$ with its
logarithmic derivative. All divisions by $k$ are legal since $d\lt p$.
When $d=0$ the empty calculation gives $W=1$.

## 5. An exact test and the unresolved quantifier

Fix $w=w_{d-k}$, $1\le k\le d$. For each specific finite expression
$\tau$ let $P_\tau(X)$ be its monic
[output polynomial](RectangularBoxElementaryValues.md#2-a-polynomial-for-every-term),
including every branch and taking 1 for an empty set of outputs.
Its coefficients are computable modulo $p^n$. With $e_k$ from (6) at
precision $n$, put

```math
b_{\tau,n}=\min(n,v_p(P_\tau(e_k)))
          =\min(n,v_p(P_\tau(w))).
\tag{7}
```

The second equality follows by integrality. For a fixed term this
equals $n$ for all $n$ precisely when the term outputs $w$.
Otherwise it stabilizes at a finite integer. In particular

```math
\boxed{C_p(w,n)\to\infty\ \Longleftrightarrow\
\forall s\ge1\ \exists n\ge1\ \forall \tau,\quad
|\tau|\le s\ \Longrightarrow\ b_{\tau,n}\lt n.}
\tag{8}
```

Indeed there are only finitely many terms of size at most $s$.
If none outputs $w$, take $n$ larger than all their stabilized orders.
Conversely such a test excludes each fixed term from outputting $w$,
so the unbounded criterion applies. Furthermore a failed polynomial
congruence excludes even a matching branch at that precision. The
converse need not hold at one precision. For $P=X^2$ and $w=p$,
$P(w)$ vanishes modulo $p^2$ while neither copy of the zero root
matches $p$ to two digits. For the exact minimum at one precision
use the [branch test](RectangularBoxElementaryValues.md).

Equations (1) and (3)–(7) compute the inner test in (8). What is missing is
a proof that a separating precision **exists for every size** for the
true recurrence and every target. Uniqueness of $A$ only removes the
freedom to perturb the series. Differential transcendence of the
function coexists with elementary values at all integer arguments,
since (1) makes $A$ rational there and the box counts give $F$ there.

Even if $W=T^m(T+w_m)$ with $w_m\ne0$, we would have to exclude
**every** nonzero $t\in E\cap\mathcal O$ with $F(t)=0$, since
$t^2=-w_m$ and $E$ is algebraically closed. M3–M5 still permit
isolated exceptions. In higher degree even excluding all elementary
nonzero roots would leave possible cancellations in their symmetric
functions. For example, over $E$ a transcendental $u$ and $1-u$
have elementary sum. This example illustrates the logical issue,
without asserting that such a pair occurs in $W$.

## 6. A limitation of the pole argument

**M6.** Even retaining all the pole sums used in M1a, the rational
first-difference form, the initial conditions and **every** level
valuation can leave an elementary lower coefficient. The following
example changes the rational function on the right of (1). It is
**not a counterexample for MacMahon boxes**.

Take $p=7$, $\xi=(2,2,1)$, $D=20$, $t_0=1/2$ and write
$\lambda(q)=\prod_{i=1}^{6}(1-49q^2/i^2)^{7-i}$. By
[double telescoping](RectangularBoxFixedValues.md#two-integer-entries)
at $(1,1,1/2)$,

```math
F(t_0)=\log_7 u,\qquad u=\lambda(3/2)/\lambda(1)\in1+49\mathbb Z_7.
```

Here $u$ is rational. The [ordinary case](RectangularBoxLevelLaw.md)
gives $G/7^4$ a restricted integral unit. Hence
$v_7(u-1)=v_7(F(t_0))=4$. Put $a=64(u-1)$ and

```math
F_*(t)=F(t)-\log_7(1+a t^6)=Dt^4G_*(t^2).
```

Then $F_*(t_0)=0$ exactly. The constant coefficient of $G_*$ is
unchanged. Every term of log index $i\ge2$ has order
$4i-v_7(i)>4$, so

```math
7^{-4}G_*(T)\equiv 7^{-4}G(0)-\frac{a}{7^4D}T\pmod 7.
```

The reduction is linear. Its prepared factor therefore has degree
one, and the known root gives the exact polynomial

```math
W_*(T)=T-1/4.
```

This is even within the numerical degree bound at 7.
For $s=0$, $1-1/4$ is a unit, and for $s\ge1$ so is
$7^{2s}-1/4$. Consequently $v_7(F_*(7^s))=4s+4=v_7(F(7^s))$
for every $s\ge0$. The nonzero lower coefficient $-1/4$ has bounded
expression size.

On the other hand, for $A_*=F_*'/t$,

```math
A_*=A-B,\qquad B(t)=\frac{6at^4}{1+at^6},\qquad
\Delta A_*=R-\Delta B.
```

Here $B$ is rational, regular on the disc and zero at zero.
In each orbit modulo $\mathbb Z$ every principal-part coefficient
of $\Delta B$ sums to zero, also after any number of derivatives.
Thus M1a's obstruction survives in full. Indeed $A_*$ is still
differentially transcendental because $A$ is and $B$ is rational.
The right side changes even at zero since $\Delta B(0)=6a/(1+a)\ne0$.
A proof of the desired growth using (1) has to use information
beyond these pole sums and valuations.
