# Finitely many rational zeros with bounded denominators

**Audited proof draft · RECTBOX-M5.** Fix a prime $p\ge5$. On any fixed
rational grid in $\mathbb Z_p^3$ there are only finitely many positive
triples where the seven-term MacMahon logarithm vanishes. The sides can
vary independently. In particular, at a fixed positive rational dilation
only finitely many primitive integer boxes can give a root of $W$.

> This is an unconditional finiteness argument. It gives no effective
> bound for the exceptional boxes and does not exclude an isolated
> elementary value. See the
> [recurrence results](RectangularBoxMacMahonRecurrence.md) and
> [audit and sources](RectangularBoxRecurrenceAudit.md).
> No priority claim is made.

## 1. Statement and the integral cases

Let $f$ be the even restricted series of the
[seven-term identity](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms).
For $X,Y,Z\in\mathbb Z_p$ put

```math
\Phi(X,Y,Z)=f(X)+f(Y)+f(Z)+f(X+Y+Z)
            -f(X+Y)-f(X+Z)-f(Y+Z).
```

**Theorem M5.** For each integer $b\ge1$ prime to $p$, the set

```math
\{(A,B,C)\in\mathbb Z_{>0}^3:\Phi(A/b,B/b,C/b)=0\}
```

is finite. Thus the result also holds for any bound on the reduced
denominators of the three positive rational arguments in $\mathbb Z_p$,
by taking a common multiple prime to $p$.

For a positive integer box $\xi=(x_0,y_0,z_0)$ with no common factor
$p$, the [level law](RectangularBoxLevelLaw.md#4-from-a-series-to-a-single-polynomial)
and the seven-term identity give

```math
\Phi(t\xi)=x_0y_0z_0(x_0+y_0+z_0)t^4G_\xi(t^2),\qquad
G_\xi(T)=p^\mu V_\xi(T)W_\xi(T),
```

where $V_\xi$ is a unit on the closed unit disc. Hence even if the
positive dilation $t=a/b$ varies over all $a\in\mathbb Z_{>0}$, there
are only finitely many pairs $(a,\xi)$ with $W_\xi(t^2)=0$. Each
exceptional triple in M5 has only finitely many common divisors $a$.
For $W_\xi=T^m(T+w_m)$ this bounds the number of boxes with
$w_m=-(a/b)^2$ for some $a$. It leaves
[unbounded expression size](RectangularBoxElementaryValues.md) at a
specified coefficient open.

If at least two of $A,B,C$ are divisible by $b$, the
[two-integer case of P2](RectangularBoxFixedValues.md#3-a-test-that-rules-out-individual-values)
already gives nonvanishing. To apply P2, divide the numerator triple
by its largest common power $p^e$ and take $t=p^e/b$. In particular
the set is empty for $b=1$. Below we take $b\ge2$.

## 2. A finite set of primes for all the zeros

Let $S_i$ run over the seven nonempty subset sums of $A,B,C$, with
multiplicity. Write $\epsilon_i=1$ for singles and the total, and
$\epsilon_i=-1$ for pairs. The
[MacMahon recurrence](RectangularBoxFixedValues.md#2-the-first-nonzero-coefficient-and-odd-zeta-values)
uses $\delta^2 f(q)=f(q+1)-2f(q)+f(q-1)$ and gives

```math
\delta^2 f(q)=\log_p\lambda(q),\qquad
\lambda(q)=\prod_{j=1}^{p-1}(1-p^2q^2/j^2)^{p-j}.
```

For $q\in b^{-1}\mathbb Z_{\ge0}$ set

```math
Q(q)=\prod_{\substack{1\le k\lt pq\\p\nmid k}}(pq-k)^k,\qquad
K=2\sum_{j=1}^{p-1}(p-j)\log_p j.
```

Every factor is a positive rational $p$-unit. The upper bound is in
the ordinary real order. For $q\ge1$ shift $k$ by $p$ in $Q(q+1)$
and by $-p$ in $Q(q-1)$ to express all bases as $pq-j$. The exponents
for $j>p$ cancel as $(j+p)-2j+(j-p)=0$. The remaining exponents give

```math
\delta^2\log_p Q(q)
=\sum_{0\lt |j|\lt p}(p-|j|)\log_p(pq-j)
=\log_p\lambda(q)+K.
```

Here $\log_p(-1)=0$. Thus $f(q)-\log_p Q(q)+Kq^2/2$ is affine on
each progression $q=r/b+n$, $0\le r\lt b$, $n\ge0$ integral. The
second difference for $n\ge1$ suffices. Since
$\sum_i\epsilon_i S_i^2=0$, a zero forces

```math
R=\prod_i Q(S_i/b)^{\epsilon_i},\qquad \log_p R\in V, \tag{1}
```

where $V$ is the fixed rational span of the $2b$ affine coefficients.

The logarithm is injective on positive rational $p$-units. Indeed
raising to $p-1$ puts a unit in $1+p\mathbb Z_p$, where the logarithm
is injective, and positivity removes any sign. Choose a basis from the
logarithms in (1) for their span over $\mathbb Q$. By clearing
denominators and using injectivity, some positive power of every $R$
is a product of integer powers of the finitely many basis rationals.
Thus **a single finite set of primes** $\mathcal P$ contains every
prime dividing a numerator or denominator of any such $R$. We may
include $p$ and the primes dividing $b$. This argument does not
compute the basis.

## 3. Large primes in fixed residue classes

Suppose there are infinitely many zeros. By symmetry and passage to a
subsequence take $A\le B\le C$ with fixed residues modulo $b$, and

```math
T=A+B+C\longrightarrow\infty,\qquad
(A/T,B/T,C/T)\longrightarrow(x,y,z),\qquad s_i=\lim S_i/T.
```

Here $0\le x\le y\le z$ and $x+y+z=1$. We keep the exact integers
$S_i$ as well as the limits $s_i$ because some limiting sides may
vanish.

Fix $v>0$ outside the set of breakpoints $s_i/m$ with $s_i>0$ and
$m$ a positive integer. This set is locally finite away from zero.
Choose a closed interval $[\alpha,\beta]$ with $v$ in its interior,
$\alpha>0$ and no breakpoints. For each unit class $a\bmod b$ there
are at least two distinct primes

```math
u\equiv a\bmod b,\qquad \alpha pT\lt u\lt\beta pT
```

for all sufficiently large $T$. Indeed the count is asymptotic to
$(\beta-\alpha)pT/(\varphi(b)\log T)$ by the prime number theorem in
arithmetic progressions for fixed modulus
([Kedlaya, Theorem 5.10](https://kskedlaya.org/ant/chapter-5.html),
[Rudnick's course notes, Section 2](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf#page=2)).
These primes avoid $\mathcal P$ and satisfy $u^2>pT$ eventually.

In $Q(S_i/b)$ a prime $u$ then contributes exactly $k$ to the
valuation from a factor of index $k$ precisely when
$pS_i-bk=mu$ for some integer $m\ge1$. We have $p\nmid k$ if and
only if $p\nmid m$, since $p\nmid bu$. Integrality of $k$ gives
$m\equiv p a^{-1}S_i\bmod b$. The inequality $mu\lt pS_i$ is
equivalent to $mv\lt s_i$ for all sufficiently late triples and
all primes in the interval. Only $m\le1/\alpha$ need be considered,
and the interval misses all breakpoints. Hence

```math
0=b\,v_u(R)=
\sum_i\epsilon_i
\sum_{\substack{m\ge1,\ mv\lt s_i\\
                 m\equiv p a^{-1}S_i\bmod b\\p\nmid m}}
(pS_i-mu). \tag{2}
```

The two choices of $u$ give the same index sets. This affine function
of $u$ vanishes twice, so its constant term vanishes.

For a unit class $r\bmod b$, define the unrestricted sum

```math
F_r(v)=\sum_i\epsilon_i S_i
\#\{m\in\mathbb Z_{>0}:mv\lt s_i,\ m\equiv rS_i\bmod b\}.
```

As $a$ varies, $pa^{-1}$ runs over all unit classes. Removing
$m=pn$ from $F_r(v)$ therefore gives, by (2),

```math
F_r(v)=F_{r p^{-1}}(pv).
```

The argument $pv$ is again outside the breakpoints, since
$pv=s_i/m$ would give $v=s_i/(pm)$. Iterate until $p^jv>1$,
when the right side is zero. Only finitely many intervals and
residue classes enter this iteration. Thus for each such $v$ we have
$F_1(v)=0$ for all sufficiently late triples.

## 4. Simultaneous identities for the limiting shape

Take the jump of $F_1(v)$ at $v=1/h$, for fixed real $h>0$, by
choosing one ordinary point on either side with no other breakpoint
between them. This gives

```math
\sum_{\substack{i:s_i>0\\ h s_i\in S_i+b\mathbb Z}}
     \epsilon_i S_i=0. \tag{3}
```

If $1/h$ is not a breakpoint the sum is empty. The threshold in
the sequence for (3) could depend on $h$. However, the residues
$S_i\bmod b$ are fixed, and only finitely many subsets of the seven
indices can occur. Choose one representative $h$ for each occurring
subset. Beyond the maximum of these finitely many thresholds, (3)
holds **simultaneously** for all $h>0$.

For $L>0$ define

```math
I_L=\{i:s_i>0,\ L/s_i\in\mathbb Z_{>0}\},\qquad
U_i=\exp(2\pi\mathrm i S_i/b).
```

The phases are ordinary complex roots of unity. We claim

```math
\sum_{i\in I_L}\epsilon_i S_i s_i U_i^{L/s_i}=0, \tag{4}
```

```math
\sum_{i\in I_L}\epsilon_i s_i^2 U_i^{L/s_i}=0. \tag{5}
```

For each late triple, multiply (3) by $\exp(2\pi\mathrm i Lh/b)$
and sum over the union of its seven progressions restricted to
$0\lt h\le H$, omitting the indices with $s_i=0$. Divide by $H$.
For each remaining $i$ the progression has spacing $b/s_i$, and the
exponential advances by the ratio $\exp(2\pi\mathrm i L/s_i)$.
If this is different from one the geometric sum is bounded as
$H\to\infty$. Otherwise the phase is $U_i^{L/s_i}$ throughout
and the number of terms divided by $H$ tends to $s_i/b$. Multiplying
the limit by $b$ gives (4). Dividing (4) by $T$ and taking the
sequence limit gives (5).

## 5. Excluding every limiting shape

Write $\rho,\sigma,\tau$ for the phases of $A,B,C$ respectively.
The phase of a subset sum is the corresponding product.

### Three positive limits

If $0\lt x\lt y$, at $L=x$ only the first single occurs in (5),
which is impossible.

If $0\lt x=y\lt z$, at $L=x$ equation (5) gives
$\sigma=-\rho$. At $L=2x$ the first two singles and their pair
give

```math
x^2(\rho^2+\sigma^2-4\rho\sigma)=6x^2\rho^2.
```

The only possible further term is $4x^2\tau$ if $z=2x$. It cannot
cancel a term of modulus $6x^2$.

If $0\lt x=y=z$, use $L=3x$. No pair contributes because $3/2$
is not integral. The total has modulus $9x^2$ and the three
singles together have modulus at most $3x^2$.

### One zero limit

If $x=0\lt y\lt z$, at $L=y$ equation (5) gives
$y^2\sigma(1-\rho)=0$. Hence $\rho=1$. The single $B$ and
pair $A+B$ now give $-Ay\sigma=0$ in (4), a contradiction
because $A$ is strictly positive.

If $x=0\lt y=z$, at $L=y$ equation (5) gives
$(1-\rho)(\sigma+\tau)=0$. When $\rho\ne1$, substitute
$\tau=-\sigma$ into (5) at $L=2y$. The sum becomes

```math
y^2(1-\rho^2)(\sigma^2+\tau^2)+4y^2(\rho-1)\sigma\tau
=2y^2(1-\rho)(\rho+3)\sigma^2\ne0.
```

When $\rho=1$, (4) at $L=y$ gives $-Ay(\sigma+\tau)=0$,
so again $\tau=-\sigma$. At $L=2y$ the sum in (4) becomes

```math
-Ay(\sigma^2+\tau^2)+2Ay\sigma\tau=-4Ay\sigma^2\ne0.
```

Thus neither possibility is consistent with the identities.

### Two zero limits

If $x=y=0$, at $L=z$ equation (5) gives
$z^2(1-\rho)(1-\sigma)\tau=0$. Interchange the first two
coordinates if necessary to take $\rho=1$. Equation (4) gives

```math
z\tau\big(C-(A+C)-(B+C)\sigma+(A+B+C)\sigma\big)
=Az\tau(\sigma-1)=0.
```

Thus $\sigma=1$ as well. Both $A/b$ and $B/b$ are integers,
which Section 1 excluded. This exhausts all cases since the three
limits sum to one, and proves M5.
