# What can be proved about one coefficient at one box?

**Partial answer · RECTBOX-P.** At a fixed positive integer box the
full answer is $W=1$ for every prime below $10^{11}$. At an arbitrary
prime $p\ge5$ the constant coefficient has an exact valuation in terms
of $\zeta_p(3)$. We also exclude infinite families of specific values
for the only unknown coefficient when $W=T^m(T-\alpha)$.
The general elementary-value question at positive degree remains open.
The [expression criterion](RectangularBoxElementaryValues.md) tests
finite expressions with algebraic, exponential and logarithmic operations
and gives a necessary and sufficient growth condition for a fixed value.

> **Audited proof draft · pointwise results.** The exclusions in Sections 2–5
> use classical results. Section 6 separates a further implication
> conditional on a recent transcendence claim. No higher-order
> Wolstenholme prime is exhibited. See the [audit and sources](RectangularBoxFixedAudit.md).
> No priority claim is made.

Run the [fixed-box checks](../verification/related/verify_rectangular_box_fixed.py),
[gamma checks](../verification/related/verify_rectangular_box_gamma.py)
and [rational dilation test](../verification/related/rectangular_box_fixed.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_fixed.py
python3 verification/related/verify_rectangular_box_gamma.py
python3 verification/related/rectangular_box_fixed.py 8 1 1 11 1/8
```

## 1. What is an elementary value?

Fix the prime and the positive integer sides. Allow a finite expression
starting from algebraic numbers in $\mathbb C_p$, using field operations,
algebraic extensions, the convergent $p$-adic exponential and the
$p$-adic logarithm on units. Equivalently ask for membership in the
smallest algebraically closed subfield $E$ of $\mathbb C_p$ closed
under those operations on their domains. The logarithm on units is
normalized to kill roots of unity. Allowing arbitrary $p$-adic constants
would include the answer as a constant.

The [earlier obstruction](RectangularBoxElementaryBarrier.md) concerns
a single analytic formula on an open set of sides. It gives no
obstruction at one integer point. Even proving transcendence over
$\mathbb Q$ would still allow elementary transcendental values.
The [digit formulas](RectangularBoxCoefficients.md) determine the
desired number to any precision. They use a growing number of operations.

Remove common powers of $p$ to obtain $\xi=(x,y,z)$, and put
$D=xyz(x+y+z)$. Use the [level law](RectangularBoxLevelLaw.md)
with $v_p(p)=1$ and $v_p(0)=+\infty$,

```math
G_\xi(T)=\sum_{j\ge0}g_jT^j=p^\mu V(T)W(T),\qquad
W(T)=\sum_{j=0}^d w_jT^j,\qquad m=\operatorname{ord}_0 W.
```

Here $V$ is a unit in the restricted series ring, $W$ is monic over
$\mathbb Z_p$, and all its roots have absolute value at most one.
We have $w_d=1$, $w_j=0$ for $j\lt m$, and all coefficients are known
if $m=d$. For $d=m+1$ we have $w_m=-\alpha$ where $\alpha$ is the
unique nonzero root. For any degree, all coefficients belong to $E$
if and only if all roots do, by algebraic closure and the elementary
symmetric functions. A single coefficient in higher degree need not
determine a root.

At 2 and 3 take $W=1$ with $\mu=2,4$ respectively. For $p\ge5$, put
$H_2=\sum_{i=1}^{p-1}i^{-2}$. Whenever $v_p(H_2)\le2$, the
[harmonic test](RectangularBoxValuations.md#5-a-harmonic-test-for-all-larger-primes)
gives $W=1$. This includes every remaining prime below $10^{11}$ by
[Booker et al., Theorem 1.1](https://arxiv.org/pdf/2101.11157#page=4)
and the [two nonzero residues](RectangularBoxValuations.md#the-theorem).
A zero side gives counts one and is outside the normalization.

## 2. The first nonzero coefficient and odd zeta values

Assume $p\ge5$. Let $\omega$ denote the Teichmüller character. We use
$\zeta_p(s)=L_p(s,\omega^{1-s})$ at odd integers $s\ge3$, as in
[Lai and Sprang](https://arxiv.org/pdf/2306.10393#page=2).
Let $\ell$ run over nonempty subset sums of the three sides, with
sign $\epsilon_\ell=+1$ for singles and the total, $-1$ for pairs.
For even $n\ge4$ put $A_n=D^{-1}\sum_\ell\epsilon_\ell\ell^n$.
These are positive integers.

**Theorem P1.** For $j\ge0$,

```math
\boxed{g_j=-\frac{p^{2j+4}}{2j+4}A_{2j+4}\,\zeta_p(2j+3)}.
\tag{1}
```

In particular $m$ is the least $j$ for which $\zeta_p(2j+3)\ne0$,
and $W=T^d$ exactly when the odd values from $\zeta_p(3)$ through
$\zeta_p(2d+1)$ all vanish (an empty list for $d=0$). Also

```math
\begin{aligned}
v_p(w_0)&=4+v_p(\zeta_p(3))-\mu,\\
v_p(w_m)&=2m+4+v_p(A_{2m+4})-v_p(2m+4)
             +v_p(\zeta_p(2m+3))-\mu.
\end{aligned}
\tag{2}
```

Indeed $A_4=12$, $V(0)$ is a unit and $g_m=p^\mu V(0)w_m$.
For $g_0$ the same identity with index zero holds even if it vanishes.
Thus $w_0=0$ **if and only if** $\zeta_p(3)=0$. The unit $V(0)$
matters for the full number. Replacing $w_0$ by $p^{-\mu}g_0$ would
in general drop a factor.

### Derivation of (1)

Recall the even restricted series $f$ in
[the seven-term expansion](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms).
Write $\delta^2 f(q)=f(q+1)-2f(q)+f(q-1)$. Then

```math
\delta^2 f(q)=\log_p\lambda(q),\quad
\lambda(q)=\prod_{i=1}^{p-1}(1-p^2q^2/i^2)^{p-i},\qquad
g_j=A_{2j+4}[q^{2j+4}]f(q).
\tag{3}
```

Put $h(q)=\sum_{i=1}^{p-1}\log_p(pq+i)$ and take the averages

```math
B_N(q)=p^{1-N}\sum_{a=0}^{p^{N-1}-1}h(q+a).
```

They converge in the restricted series norm to $B(q)$. Indeed the
average of $\binom{a}{k}$ for $0\le a\lt M=p^{N-1}$ is
$\binom{M-1}{k}/(k+1)$. It has a limit and absolute value at most
$k+1$. Expanding powers of $a$ in this basis with integer coefficients
bounds the norm of the average of $(q+a)^s$ by $s+1$. The coefficients
of $h$ decay exponentially, so passage to the limit is valid.
Telescoping gives $B(q+1)-B(q)=h'(q)$ by taking the difference
quotient with increment $p^{N-1}$.

Differentiate (3). Pairing the poles at $\pm i/p$ gives

```math
\delta^2 f'(q)=
\sum_{i=1}^{p-1}(p-i)\left(\frac1{q-i/p}+\frac1{q+i/p}\right)
=p\big((q+1)h'(q)-(q-1)h'(q-1)\big)
=\delta^2\big(pqB(q)\big).
```

A continuous function with zero centered second difference on
$\mathbb Z_p$ is affine, first on the nonnegative integers and then
by density. Therefore $f'(q)-pqB(q)$ is affine. For even $r\ge2$,

```math
[q^r]B_N(q)=-\frac{p^{r+1}}r
 \left(p^{-N}\sum_{\substack{1\le u\lt p^N\\p\nmid u}}u^{-r}\right).
```

The parenthesis tends to $r\zeta_p(r+1)$. To see this, set $H=p^2$,
split into $u=i+Ha$ over unit residues $1\le i\lt H$ and apply
[Lai and Sprang, (2.4) and Lemma 2.10](https://arxiv.org/pdf/2306.10393#page=11)
with $D$ there equal to $H$ and argument $r+1$. The factor
$\omega(i/H)^{-r}$ in that lemma cancels the Teichmüller part inside
the integral. The factor $H^r$ from $(i/H+a)^{-r}$ leaves
$r\zeta_p(r+1)=H^{-1}\sum_i\int_{\mathbb Z_p}(i+Ha)^{-r}\,da$
with Volkenborn integration. Comparing $q^{r+1}$ in $f'$ gives
(1) with $r=2j+2$.

## 3. A test that rules out individual values

**Theorem P2.** Let $p\ge5$ and let $t$ be a nonzero rational.
Form the four signed entries

```math
t(x,y,z,-x-y-z).
```

Then $W(t^2)\ne0$ in each of the following cases.

1. The reduced denominator of $t$ is divisible by $p$.
2. At least two signed entries are ordinary integers.
3. Exactly one signed entry is an integer and the fractional parts
   of the remaining three are permuted, with multiplicities, by
   $u\mapsto\{pu\}$. Here $\{u\}=u-\lfloor u\rfloor$.

Section 5 gives a more general finite linear algebra test containing
case 3. **If $d=m+1$, each exclusion says $w_m\ne-t^2$ at this
particular box.** In any degree it excludes the corresponding linear
factor. Case 1 follows from integrality of the roots. In the rest
assume $t$ is $p$-integral. For example every denominator dividing
both $p-1$ and at least one of $x,y,z,x+y+z$ works, with arbitrary
nonzero numerator. If two entries are integral no condition modulo
the denominator is needed.

### Two integer entries

Write $\Delta_a F(q)=F(q+a)-F(q)$ and recall

```math
\Phi(X,Y,Z)=\Delta_X\Delta_Y\Delta_Z f(0),\qquad
\Phi(tx,ty,tz)=Dt^4G_\xi(t^2).
\tag{4}
```

Since $f$ is even and $f(0)=0$, $\Phi$ equals the sum of $f$ on
the four entries minus its sum on the three pair partitions, taking
one pair sum per partition. Thus permutations and simultaneous
negation preserve the value. If all four are integers, use $|t|$
in the ordinary real sense. The three positive integer sides give a
[unit quotient](RectangularBoxValuations.md#1-an-exact-product-for-one-dilation)
greater than one over the reals and in $1+p^2\mathbb Z_p$. Its
$p$-adic logarithm (4) is nonzero.

Otherwise, put the two integers first as $X,Y$ and write the
third entry as $Z$. For a nonzero integer $a$ let $I_a$ be the
integers from $\min(0,a)$ up to but excluding $\max(0,a)$.
Double telescoping in (3) gives

```math
\Phi(X,Y,Z)=\operatorname{sgn}(XY)\log_p
 \prod_{i\in I_X,\,j\in I_Y}
 \frac{\lambda(i+j+1+Z)}{\lambda(i+j+1)}.
\tag{5}
```

Pick any prime $\ell$ dividing the reduced denominator of $Z$.
For every integer $n$ and $1\le i\lt p$, the numerator
$i^2-p^2(n+Z)^2$ has strictly negative $\ell$-adic valuation, since
$\ell\ne p$. The counterpart $i^2-p^2n^2$ is a nonzero integer.
The product in (5) therefore has strictly negative $\ell$-adic
valuation. It belongs to $1+p^2\mathbb Z_p$ and is different from
one, so its logarithm cannot vanish. This proves case 2 for signed
steps of either orientation.

## 4. One integer entry and gamma values

Permute and negate if necessary so the integer is $X=N>0$.
Write the others as $Y,Z,U$ with $N+Y+Z+U=0$. None is an integer.
Let $\Gamma_p$ be Morita's continuous gamma function on $\mathbb Z_p$,
normalized by $\Gamma_p(0)=1$ and

```math
\frac{\Gamma_p(q+1)}{\Gamma_p(q)}
 =\begin{cases}-q&q\in\mathbb Z_p^\times,\\-1&q\in p\mathbb Z_p.\end{cases}
```

We use $\Gamma_p(q)\Gamma_p(1-q)=\pm1$. Indeed this product changes
by at most a sign under unit steps by the recurrence, and continuity
extends the assertion from integers. Set

```math
L(q)=\log_p\Gamma_p(1+pq),\qquad
R_N(q)=\prod_{\substack{1\le j\lt pN\\p\nmid j}}(pq+j)^{pN-j}.
```

Then, up to an affine function of $q$,

```math
\Delta_N f(q)=pN L(q)+\log_p R_N(q).
\tag{6}
```

For $N=1$, take the backward difference of the right side. Use
$L(q)-L(q-1)=h(q-1)$ and reindex $j\mapsto p-j$ to obtain
$\sum_{j=1}^{p-1}(p-j)(\log_p(pq+j)+\log_p(pq-j))$.
This equals (3) plus a constant. The difference of the two sides
of (6) is therefore affine by continuity. Sum the result over
$q,q+1,\ldots,q+N-1$. In block $a$ with $0\le a\lt N$, a factor
$pq+pa+j$ with $1\le j\lt p$ has exponent
$(p-j)+p(N-1-a)=pN-pa-j$ by the recurrence for $L$.
This gives (6).

Apply $\Delta_Y\Delta_Z$ to (6) at zero, killing the affine term.
Use the gamma recurrence to shift each rational argument into
$[0,1)$, picking up only rational $p$-units. Write $r_Q=\{pQ\}$
for $Q=Y,Z,U$. Since $\{p(Y+Z)\}=1-r_U$, reflection gives

```math
\Phi(N,Y,Z)=\log_p(C\,P^{-pN}),\qquad
P=\Gamma_p(r_Y)\Gamma_p(r_Z)\Gamma_p(r_U),\quad
C\in\mathbb Q^\times,\quad v_p(C)=0.
\tag{7}
```

All factors inside this logarithm are in $\mathbb Z_p^\times$.
If the value were zero, $C\,P^{-pN}$ would be a root of unity.
In particular $P$ would be algebraic, and at any complex embedding
the ordinary absolute value of $P^{pN}$ would be $|C|$.

Under the permutation condition the $r_Q$ form complete orbits of
multiplication by $p$ modulo one, with repetitions allowed. For an
orbit $O$ of length $h$, the [Gross–Koblitz formula](https://arxiv.org/pdf/1511.09192#page=4)
makes the corresponding product of gamma values algebraic with
complex absolute value

```math
p^{h/2-\sum_{u\in O}u}.
```

Indeed the nontrivial Gauss sum over $\mathbb F_{p^h}$ has modulus
$p^{h/2}$ and the factor removed has modulus $p^{\sum_{u\in O}u}$
since $\pi^{p-1}=-p$. Now $r_Y+r_Z+r_U$ is 1 or 2. Thus
$|P|=p^{1/2}$ or $p^{-1/2}$. Squaring $|P|^{pN}=|C|$ gives a
rational equality impossible by taking $v_p$. This proves case 3.

## 5. A larger unconditional test

Let $b$ be any common denominator of $r_Y,r_Z,r_U$ prime to $p$,
for instance their least common denominator or the reduced denominator
of $t$. Necessarily $b\ge3$ since three copies of $1/2$ cannot sum
to an integer. Use formal basis
vectors $e_u$ indexed by nonzero fractions in $[0,1)$ of denominator
dividing $b$, with $e_0=0$. Write $e$ for
$e_{r_Y}+e_{r_Z}+e_{r_U}$. Make a rational vector space $S$ spanned
by these rows.

- **Reflection.** $e_u+e_{1-u}$ for $0\lt u\lt 1$ on this grid.
- **Multiplication.** $\sum_{a=0}^{k-1}e_{(s+a)/k}-e_s$
  for $k\ge2$ dividing $b$ and $s=0,k/b,\ldots,(b-k)/b$.
- **Orbits.** $\sum_{u\in O}e_u$ for each nonzero orbit as in Section 4.

**Theorem P3.** In the one-integer case, $e\in S$ suffices to exclude
$W(t^2)=0$. This is an exact rational row reduction test.

For an integral vector $v$ write $P_v=\prod_u\Gamma_p(u)^{v_u}$
and $\beta(v)=\sum_{u\ne0}(1/2-u)v_u$. We claim that for each
integral $v\in S$ the product is algebraic and for some positive
integer $a$,

```math
|P_v|^a=p^{a\beta(v)}R,\quad a\beta(v)\in\mathbb Z,\qquad
R\in\mathbb Q_{>0},\quad v_p(R)=0
\tag{8}
```

in every complex embedding. It suffices to prove this for generators
and clear denominators. Reflection and orbits were checked above.
For multiplication $\beta$ is zero by summation, including $s=0$.
Put $J(s)=\prod_{a=0}^{k-1}\Gamma_p((s+a)/k)/\Gamma_p(s)$,
with a single denominator for the product. The recurrence gives
$J(s+1)/J(s)=k^{-1}$ on units and 1 otherwise. Reflection yields
$J(0)^4=1$, allowing the self-paired fraction $1/2$. At a nonnegative integer $n$,

```math
J(n)=J(0) k^{-n+\lceil n/p\rceil}.
```

Let $n$ tend $p$-adically to $s$, keeping the residue modulo $p$
fixed. The exponent tends to $c=-s+(s+\delta)/p$ where
$0\le\delta\lt p$ and $s+\delta\in p\mathbb Z_p$.
Set $A=2(p-1)\operatorname{den}(c)$ using the positive reduced
denominator. This kills $J(0)$ and makes $Ac/(p-1)$ integral.
Continuity of exponentiation with base $k^{p-1}\in1+p\mathbb Z_p$
gives $J(s)^A=(k^{p-1})^{Ac/(p-1)}=k^{Ac}$. This proves (8).
Since $\beta(e)=\pm1/2$,
raising $|P|^{pN}=|C|$ to the power $a$ now gives the same
contradiction as before.

For example take $t=1/8$, $(x,y,z)=(8,1,1)$ and $p\equiv3\bmod8$.
The fractions $1/8,1/8,6/8$ move to $3/8,3/8,2/8$. They are not
permuted. Writing $e_j$ here for $e_{j/8}$, the vector
$2e_3+e_2$ is the sum of the orbit $e_1+e_3$ and the reflection
$e_3+e_5$, minus the multiplication row $e_1+e_5-e_2$.

## 6. Conditional extension and open cases

Suppose every algebraic monomial in the gamma values on the grid
has exponent vector in $S$. This is the direction of
[Baker's preprint, Theorem 1.1(1),(6)](https://hexagonmath.org/pdf/2612.11489v1#page=2)
needed here. We treat that input as a hypothesis. Then (7) and
Theorem P3 exclude **every** nonzero rational $t$ with at least one
integral signed entry. Indeed a zero would imply algebraicity of $P$,
forcing $e\in S$, a contradiction. Sections 2–5 do not require
this input.

Even the conditional extension leaves cases where all four signed
entries are nonintegral. For example take the unit cube with $t=1/2$.
The test concerns proposed negative rational squares for $w_m$ when
$d=m+1$. It does not exclude other rationals, general algebraic
values or arbitrary elements of $E$. In higher degrees (1) describes
the series before preparation, and (2) gives orders. Finding a finite
elementary expression for each $w_j$ remains open. Neither finite algebraic
independence of zeta values nor a functional transcendence theorem
alone settles a convergent infinite relation at a fixed input.

## 7. A finite test for any individual coefficient

This test is independent of the gamma and zeta arguments. It works
also when there are several unknown coefficients. Given bounds on
degree and height, it either **rules out all algebraic values in
those bounds** or isolates one candidate for a chosen $w_j$.
It never infers equality from finitely many digits.

For degree bound $L\ge1$ and height bound $H\ge1$, measure height by
the largest absolute coefficient of the primitive integer minimal
polynomial with positive leading term. Choose the least $n\ge1$ with

```math
p^n>\big(L(L+1)H^2\big)^L.
\tag{9}
```

For $0\le j\le d$, choose any integer representative $c$ of
$w_j\bmod p^n$ using the [finite formula](RectangularBoxCoefficients.md#2-a-single-ratio-for-each-coefficient).
At 2 and 3 take $j=0$, $c=1$ directly.

**Proposition P4.** There is at most one algebraic number of these
bounds in $c+p^n\mathbb Z_p$. To detect it, enumerate primitive
irreducible polynomials $P$ of these bounds and positive leading
coefficient. Retain precisely those satisfying

```math
e=v_p(P'(c))\lt n,\qquad v_p(P(c))\ge n+e.
\tag{10}
```

Each retained polynomial specifies its unique root in this ball.

**Proof.** For distinct candidate polynomials the resultant is a
nonzero integer. The same holds for $P$ and $P'$ by separability.
In each case its ordinary absolute value is at most the right side
of (9). Indeed the Sylvester determinant has at most $2L$ rows,
each polynomial row has Euclidean norm at most $\sqrt{L+1}H$,
and at most $L$ derivative rows carry an extra factor of $L$.
Apply Hadamard's inequality. The resultant is an integer polynomial
combination of the two polynomials by the adjugate identity.
Consequently they cannot both vanish at $c$ modulo $p^n$.

A root in this ball forces $P(c)\equiv0\bmod p^n$. Hence at most
one polynomial is possible and $e\lt n$. Taylor expansion at $c$
then gives the second condition in (10). Conversely, divide
$P(c+p^n X)$ by $p^{n+e}$. The constant term is integral, the
linear coefficient is a unit, and all terms of degree at least
two vanish modulo $p$. The unique simple residue root lifts uniquely
by Hensel's lemma. This proves the proposition. Replacing $c$ by
$c+p^nu$ preserves $e$ when $e\lt n$ and changes $P(c)$ by a
multiple of $p^{n+e}$. The test needs only the stated $n$ digits.

The [bounded search](../verification/related/rectangular_box_algebraic.py)
computes the constant coefficient of $P$ from the other ones modulo
$p^n$ since $p^n>2H$. It uses Kronecker's finite factor test on
survivors. A factor of degree at most half that of $P$ has integer
values dividing those of $P$ at any chosen nonroot integers. Enough
such values determine it by interpolation. This exhaustive search
is intended for small bounds. For example the following selects
$w_0$ with degree bound 2 and height bound 4.

```sh
python3 verification/related/rectangular_box_algebraic.py 1 2 4 7 0 2 4
```

If the test finds a candidate but the coefficient is different,
increasing the precision eventually distinguishes them. If $c$
is already known to come from a bounded algebraic number, (10)
identifies that number exactly. Without that assumption even a
surviving rational candidate is only a possibility. For example
$1$ and $1+p^n$ give the same input residue. The test bounds the
degree and height of proposed algebraic answers. It imposes no bound
on elementary expressions involving exponentials or logarithms.
