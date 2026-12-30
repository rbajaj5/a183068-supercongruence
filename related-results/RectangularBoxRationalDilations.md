# Two rational root exclusions with no integral signed entry

**Audited proof draft · RECTBOX-M3.** At the unit cube, $W(1/16)$ and $W(1/36)$
are nonzero for every $p\ge5$. Both are instances of a test for
rational dilations that works even when all four signed entries are
nonintegral. It complements the
[fixed-box exclusions](RectangularBoxFixedValues.md#3-a-test-that-rules-out-individual-values).
The exact MacMahon recurrence reduces the required values to logarithms
of rational units. An ordinary prime valuation detects nonvanishing.

> The proof uses no transcendence hypothesis. It does not prove
> [unbounded expression size](RectangularBoxElementaryValues.md)
> for any individual coefficient. No prime with a nonconstant $W$ is
> exhibited. See the [audit and sources](RectangularBoxRecurrenceAudit.md).
> No priority claim is made.

## 1. Statement

Fix $p\ge5$ prime, positive integer sides $\xi=(x,y,z)$ with no common
factor $p$, and a nonzero rational $t\in\mathbb Z_p$. Write $\{u\}$
for the ordinary fractional part and form the four signed entries

```math
(A_1,A_2,A_3,A_4)=pt(x,y,z,-x-y-z).
```

**Theorem M3.** We have $W_\xi(t^2)\ne0$ if the fractional parts of
the entries, in some order, have either form below.

1. **Duplication.** $a,a,b,b$ with $0\lt a,b\lt1$ and
   $a+b\equiv1/2\bmod1$. Equality $a=b$ is allowed.
2. **Triplication.** $a,a,a,1/2$ with $a=1/6$ or $5/6$.

The same conditions can be tested with the factor $p$ omitted.
Indeed multiplication by $p$ permutes fractions on the common
denominator grid, fixes $1/2$, and permutes $1/6,5/6$.
At the cube take $t=1/4,1/6$ respectively. The first case also
allows arbitrarily large denominators, for example $t=1/(2k)$ at
$(1,1,k-1)$ with $k\ge2$ prime to $p$. If
$W=T^m(T+w_m)$, each exclusion gives $w_m\ne-t^2$. In higher
degree it rules out the factor $T-t^2$. Neither case covers
$t=1/2$ at the cube.

## 2. Two sums from the recurrence

Use $e(s)=1$ on $\mathbb Z_p^\times$ and zero elsewhere in
$\mathbb Z_p$. Let $g(s)=\log_p s$ on units and zero elsewhere.
For $v=g,e$ interpolate the following sums from nonnegative integers.

```math
h_v(n)=\sum_{i=0}^{n-1}v(i),\qquad
K_v(n)=-\sum_{i=0}^{n-1}i\,v(i),\qquad
F_v(s)=s h_v(s)+K_v(s).
```

These give continuous functions on $\mathbb Z_p$. Indeed each
summand modulo $p^M$ has some period $p^k$ by uniform continuity,
so sums over $p^{k+M}$ consecutive terms vanish modulo $p^M$.
With $\Delta$ the forward step-one difference we have
$\Delta h_v(s)=v(s)$, $\Delta K_v(s)=-s v(s)$ and
$\Delta F_v(s)=h_v(s+1)$. Evenness of $v$ gives

```math
h_v(1-s)=-h_v(s),\qquad K_v(1-s)=K_v(s),\qquad F_v(-s)=F_v(s).
```

For the first two identities compare forward differences and values
at zero, then substitute into the definition of $F_v$ for the third.
In particular $h_v(1/2)=0$. The functions $h_g,F_g$ realize the
first and shifted second log-gamma recurrences of
[Kamano, Section 5](https://www.impan.pl/shop/publication/transaction/download/product/83623#page=11).

Choose one pair sum $P_i$ for each of the three partitions of the
four entries into two pairs. For an even function $B$ write
$\mathcal D B=\sum_{i=1}^4 B(A_i)-\sum_{i=1}^3 B(P_i)$.
The other choice for any pair just reverses its sign. We have

```math
\mathcal D F_g=\Phi(t\xi)=xyz(x+y+z)t^4G_\xi(t^2),\qquad
\mathcal D F_e=0.
\tag{1}
```

Indeed the centered second difference of $F_g$ is $g$. Thus the
centered step-$p$ second difference at $pq$ is

```math
\sum_{i=1}^{p-1}(p-i)\big(g(pq+i)+g(pq-i)\big)
=2\sum_{i=1}^{p-1}(p-i)\log_p i+\log_p\lambda(q),
```

where $\lambda(q)=\prod_{i=1}^{p-1}(1-p^2q^2/i^2)^{p-i}$.
By the [exact recurrence](RectangularBoxFixedValues.md#2-the-first-nonzero-coefficient-and-odd-zeta-values),
$F_g(pq)-f(q)$ therefore has constant second difference. It is
even and zero at zero, hence a multiple of $q^2$ by induction on
integers and continuity. The identity $\sum A_i^2=\sum P_i^2$
cancels this term in the [seven-term sum](RectangularBoxElementaryBarrier.md#2-one-function-and-seven-linear-forms).
For $u\in p\mathbb Z_p$ we also have $F_e(u)=c u^2$ with
$c=(p-1)/(2p)$ by summing first at nonnegative multiples of $p$.
This proves (1). By [preparation](RectangularBoxLevelLaw.md#4-from-a-series-to-a-single-polynomial),
it suffices to show $\mathcal D F_g\ne0$.

## 3. Removing the integer shifts

All entries and pair sums in the theorem are nonintegral rationals
in $p\mathbb Z_p$. For such a $u$ put $\rho=\{u\}$ and define

```math
R_v(u)=u h_v(\rho)+K_v(\rho),\qquad
S(u)=\sum_{\substack{1\le j\lt |u|\\p\nmid j}}j,\qquad
L(u)=\prod_{\substack{1\le j\lt |u|\\p\nmid j}}(|u|-j)^j .
```

Here $|u|$ is the ordinary real absolute value. For $u>0$ the
first differences give $F_v(u)-R_v(u)=\sum_{1\le j\lt u}jv(u-j)$.
The argument is a unit exactly when $p\nmid j$. Reflection makes
$R_v$ even, so for either sign we get

```math
F_g(u)=R_g(u)+\log_p L(u),\qquad F_e(u)=R_e(u)+S(u).
\tag{2}
```

Set $\ell_g(k)=\log_p k$ and $\ell_e(k)=0$. For $k=2,3$ we use

```math
\begin{aligned}
\sum_{i=0}^{k-1}h_v((s+i)/k)-h_v(s)
 &=-h_e(s)\ell_v(k),\\
\sum_{i=0}^{k-1}K_v((s+i)/k)-K_v(s)/k
 &=\sum_{i=0}^{k-1}K_v(i/k)-K_e(s)\ell_v(k)/k .
\end{aligned}
\tag{3}
```

Compare forward differences using $v(s/k)=v(s)-e(s)\ell_v(k)$.
The constants follow by setting $s=0$ and using reflection.
The first identity for $g$ is Morita's distribution formula,
as in [Finat, (7)](https://arxiv.org/pdf/1702.04200#page=2).

For later use, if $\delta\in\{0,\ldots,p-1\}$ and
$s+\delta\in p\mathbb Z_p$, put $s'=(s+\delta)/p$. Then
$h_e(s)=s-s'$ and $-K_e(s)=(s(s-1)-p s'(s'-1))/2$.
Indeed at nonnegative integers $s'=\lceil s/p\rceil$ counts the
excluded multiples of $p$. In particular $K_e(1/2)=-(p-1)/8$.

Write $C=\prod_i L(A_i)/\prod_i L(P_i)$, a positive rational $p$-unit.
In each case we will express $\Phi(t\xi)$ as $\log_p C$ plus rational
multiples of $\log_p2$ and $\log_p3$. If this vanishes, clearing
denominators gives a positive rational $p$-unit with logarithm zero.
That unit must be 1 since it is a root of unity. Thus any nonzero
prime exponent in the product proves the exclusion.

## 4. Duplication

Order the entries as in case 1 and take the pair sums
$U=A_1+A_2,\ V=A_1+A_3,\ Z=A_1+A_4$. Then $V,Z$ have fractional
part $1/2$, and $\rho=\{U\}=\{2a\}\ne0$. The two fractions
$\rho/2,(\rho+1)/2$ are $a,1-b$ in some order. Reflection and (3)
give

```math
\begin{aligned}
\mathcal D R_v
&=U[h_v(a)-h_v(b)-h_v(\rho)]\\
&\quad +2K_v(a)+2K_v(b)-K_v(\rho)-2K_v(1/2)\\
&=-R_e(U)\ell_v(2).
\end{aligned}
```

Using $v=e$ and then $g$ in (1) and (2) yields

```math
\mathcal D S=0,\qquad
\Phi(t\xi)=\log_p C+\big(S(U)-cU^2\big)\log_p2.
\tag{4}
```

Let $B=S(V)+S(Z)>0$. Both $|V|$ and $|Z|$ are at least $p/2$
since their reduced denominator is 2 and their numerators are divisible
by $p$. Whenever $v_\ell(u)=-h\lt0$ for a prime $\ell$,
$v_\ell(L(u))=-h S(u)$ since subtracting an integer preserves that
valuation. For $\ell$-integral $u$ the product has nonnegative order.

If an odd prime $\ell$ divides the denominator of $U$, write
$v_\ell(U)=-h$. All four entries have this same order since
$2A_1=U+V+Z$ and $V,Z$ are $\ell$-integral. Thus
$v_\ell(C)\le-h(\sum_i S(A_i)-S(U))=-hB\lt0$ by (4).

Otherwise $U$ has denominator $2^r$ with $r\ge1$. The four entries
have order $-(r+1)$ at 2 since $V+Z$ is an integer and each of
$V,Z$ has order $-1$. The exponent of 2 in (4) is

```math
-(r+1)\sum_i S(A_i)+r S(U)+B+S(U)-cU^2
=-rB-cU^2\lt0.
```

This proves case 1.

## 5. Triplication

Order the entries as in case 2, set $H=A_4$, and take all three
pairs among the first three entries. Their common fractional part
is $s=\{2a\}$. Their sums add up to $-2H$. The $h_v$ contribution
to $\mathcal D R_v$ is $-H[h_v(a)-2h_v(s)]=Hh_e(s)\ell_v(2)$,
since the halves of $s$ in (3) are $a,1-s$ in some order.
For the $K_v$ contribution use (3) at $k=3$ and argument $1/2$.
Its three fractions are $1/6,1/2,5/6$. Reflection gives

```math
3K_v(1/6)+K_v(1/2)-3K_v(1/3)=-K_e(1/2)\ell_v(3)/2.
```

As before, applying (1) and (2) first to $e$ and then to $g$ gives

```math
\mathcal D S=0,\qquad
\Phi(t\xi)=\log_p C+Hh_e(s)\log_p2+\frac{p-1}{16}\log_p3.
\tag{5}
```

The first three entries have denominator 6 and all three pairs
have denominator 3. Since $H$ is 3-integral, we get
$v_3(C)\ge\sum_i S(P_i)-\sum_{i=1}^3 S(A_i)=S(H)>0$.
Here $|H|\ge p/2$ as in Section 4. The last term of (5) increases
the exponent of 3, proving case 2.

## 6. Reproduction

Run the [checker](../verification/related/verify_rectangular_box_rational_dilations.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_rational_dilations.py
```

At $p=5,7,11,13$ it checks $\mathcal D S=0$ and the ordinary prime
exponents exactly. It also compares (4) and (5) with the independent
level series modulo $p^{10}$ after clearing denominators, multiplying
by $p-1$ and exponentiating. The 1,616 duplication checks include
denominators 1,024 and 2,018. The 128 triplication checks include both
choices of $a$ and both signs of $H$. These primes all have $W=1$.
The checks exercise the identities without the harmonic shortcut.
