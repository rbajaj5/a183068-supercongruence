# How many integer translates can be zeros?

> **Audited proof draft · RECTBOX-M4.** At most four distinct zeros of the
> fixed-box dilation function lie in one coset modulo $\mathbb Z$.
> Three already force the coset representative to be algebraic over
> $\mathbb Q$. The result for elementary values below has no degree
> or height restriction. No priority claim is made.
> See the [recurrence audit](RectangularBoxRecurrenceAudit.md).

For any $N$ distinct translates of an input outside the elementary
field $E$, the values have rational rank at least $N-2$ modulo $E$.
This is a statement about a family of values. Whether any specified
nonzero root belongs to $E$ remains open in general. We know of no
example attaining the bound four.

Run the [exact checks](../verification/related/verify_rectangular_box_root_translates.py)
from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_rectangular_box_root_translates.py
```

## 1. The rational second difference

Fix positive integer sides $x,y,z$ and a prime $p\ge5$. Put
$S=x+y+z$ and $D=xyzS$. Count the seven subset sums $k$ with
multiplicity, using $\epsilon_k=+1$ on $x,y,z,S$ and $-1$ on
$x+y,x+z,y+z$. In particular $\sum_k\epsilon_k k^2=0$.

On the closed unit disc of $\mathbb C_p$ use the
[fixed-box identities (3) and (4)](RectangularBoxFixedValues.md)
and the [level series](RectangularBoxLevelLaw.md) to write

```math
F(t)=Dt^4G(t^2)=\sum_k\epsilon_k f(kt),\qquad
\delta^2 f(q)=\log_p\lambda(q),\qquad
\lambda(q)=\prod_{i=1}^{p-1}(1-p^2q^2/i^2)^{p-i}.
```

Here $\delta^2 f(q)=f(q+1)-2f(q)+f(q-1)$. In the primitive case
the zeros of $F$ away from zero are the square roots of nonzero roots of
the prepared polynomial $W$. Count distinct arguments throughout.

Summing the second differences with triangular weights telescopes
to $f(q+k)-2f(q)+f(q-k)$. Consequently

```math
\begin{aligned}
\delta^2F(t)&=\log_p Q(t),\\
Q(t)&=\prod_k\prod_{|j|\lt k}\lambda(kt+j)^{\epsilon_k(k-|j|)}\\
&=\prod_k\prod_{\substack{|m|\lt pk\\p\nmid m}}
            (pkt+m)^{\epsilon_k(pk-|m|)}.
\end{aligned}
\tag{1}
```

For the last equality split each quadratic factor into
$-(pkt+pj-i)(pkt+pj+i)/i^2$. All constants cancel because
$\sum_{|j|\lt k}(k-|j|)=k^2$. For $m=pr+s\gt 0$ with $0\lt s\lt p$ the
unsigned exponent before the sign $\epsilon_k$ is
$(p-s)(k-r)+s(k-r-1)=pk-m$. The second summand is zero at the
last block. Negative $m$ follows by reflection.

In the $p$-adic disc every linear factor in (1) is a unit and
$Q(t)\in1+p^2\mathcal O_{\mathbb C_p}$ by the first product.
The logarithm there is injective. As a rational function over
$\mathbb Q$, $Q$ has all finite zeros and poles strictly between
$-1$ and $1$. Its rightmost zero $1-1/(pS)$ is simple and comes
only from the total. Thus for distinct integers $j$ and integers
$b_j$ of finite support, not all zero,

```math
R(T)=\prod_j Q(T+j)^{b_j}
\quad\text{is nonconstant}.
\tag{2}
```

Indeed the least supported $j$ gives a zero or pole strictly to the
right of all finite zeros and poles of the other factors.

## 2. A complex estimate

**Lemma.** For every complex $t$ with $|t|\ge1$ one has $|Q(t)|\gt 1$.

Write $\log$ for the natural logarithm. Relabel so that $z$ is
largest. Put $C=\sum_k\epsilon_k k^2\log k$. Differencing
$s^2\log s$ three times by the side lengths gives

```math
C=\int_0^x\int_0^y\int_0^z\frac{2\,dw\,dv\,du}{u+v+w}
\ \ge\ 2xy\log(1+2z/(x+y))\ \ge\ 2\log(1+z).
\tag{3}
```

For the integral, start the three differences at $s\gt 0$ and let
$s$ decrease to zero by monotone convergence. Integrate in $w$,
then apply Jensen's inequality to the convex function
$s\mapsto\log(1+z/s)$ on $s\gt 0$. The last step uses Bernoulli's
inequality and $2xy\ge x+y$.

For $0\le u\lt 1$ set $h(u)=(1-u)\log|1-u^2/t^2|$, with $h(1)=0$ by
continuity. Pair opposite $m$ in (1). The total unsigned linear
degree for each $k$ is $(pk)^2-pk^2=p(p-1)k^2$. Removing the
multiples of $p$ from the sum for $pk$ subtracts $p$ times the
sum for $k$. Since the terms proportional to $k^2$ cancel, we get

```math
\begin{aligned}
\log|Q(t)|&=p(p-1)C+\sum_k\epsilon_k(E_{pk}-pE_k),\\
E_n&=n\sum_{m=1}^{n-1} h(m/n)-n^2\int_0^1 h(u)\,du.
\end{aligned}
\tag{4}
```

We give details of a uniform error bound, including the endpoints
$t=\pm1$. First, $|h''(u)|\le 2/(1-u)$. Indeed put

```math
v=\frac{1-u^2}{t^2-u^2},\qquad
a=\frac{6u-2}{1+u},\qquad b=\frac{4u^2}{(1+u)^2}.
```

Differentiation gives $(1-u)h''(u)=\operatorname{Re}(av-bv^2)$.
The inequality $|t^2|\ge1$ gives $|v-c|\le d$ with
$c=u^2/(1+u^2)$ and $d=1/(1+u^2)$, hence $|v|\le1$.
For $u\le1/3$ one has $|a|+b\le2$. Otherwise

```math
|a-bv|\le |a-bc|+bd\le\max\{b,a+b(d-c)\}\le2,
```

where $2-a=4(1-u)/(1+u)$ and $b(d-c)\le 2-a$.

Let $K_n(u)=\{nu\}(1-\{nu\})/2$, where braces denote fractional
part. Integration by parts twice on each interval of length $1/n$
gives $E_n=\int_0^1 K_n(u)h''(u)\,du$ since $h(0)=h(1)=0$.
At $t=\pm1$, $h'$ grows only logarithmically at 1, so the boundary
term $K_nh'$ still tends to zero and the integral converges.

We have $0\le K_{pk}\le pK_k$. Indeed $K_1$ is subadditive, since
$K_1(r)+K_1(s)-K_1(r+s)$ for $r,s\in[0,1]$ is $rs$ if
$r+s\le1$ and $(1-r)(1-s)$ otherwise. Also
$K_k(u)\le\min(1/8,k(1-u)/2)$. There are four positive and three
negative signs. Each $pK_k-K_{pk}$ is between zero and
$p\min(1/8,S(1-u)/2)$, so the signed sum has absolute value
at most four times this upper bound. It follows that

```math
\begin{aligned}
\left|\sum_k\epsilon_k(E_{pk}-pE_k)\right|
&\le 4p\int_0^1\frac{2}{1-u}
               \min\left(\frac18,\frac{S(1-u)}2\right)du\\
&=p(1+\log(4S)).
\end{aligned}
\tag{5}
```

Finally $2(p-1)\log(1+z)\gt 1+\log(12z)\ge1+\log(4S)$.
For the strict inequality take $p=5$ and $z=1$ first, then note
that $8\log(1+z)-\log z$ is increasing for $z\ge1$.
Equations (3)–(5) prove the lemma.

## 3. Distinct translates of zeros

**Theorem.** Fix $t$ on the closed $p$-adic unit disc. At most
four integers $n$ satisfy $F(t+n)=0$. If there are at least three,
$t$ is algebraic over $\mathbb Q$.

Suppose $a\lt b\lt c$ give three zeros. For $a\lt j\lt c$ put

```math
b_j=\min\{(c-b)(j-a),(b-a)(c-j)\}.
```

These are strictly positive integers. Their second differences,
after extension by zero, give the coefficients on the left in

```math
\begin{aligned}
&(c-b)F(t+a)-(c-a)F(t+b)+(b-a)F(t+c)\\
&\hspace{2em}=\sum_{a\lt j\lt c} b_j\delta^2F(t+j)
=\log_p\prod_{a\lt j\lt c}Q(t+j)^{b_j}.
\end{aligned}
\tag{6}
```

The product is 1 by injectivity. Equation (2) forces $t$ to be
algebraic. For **every** complex embedding $\sigma$ of $\mathbb Q(t)$
the lemma now forces

```math
|\sigma(t)+j|\lt 1\qquad\text{for some integer }a\lt j\lt c.
\tag{7}
```

Otherwise the absolute value of the product would exceed 1.
If five integers $a\lt b\lt c\lt d\lt e$ gave zeros, apply (7) in the same
embedding to $(a,b,c)$ and $(c,d,e)$. The two resulting integers
would differ by at least 2, contradicting the triangle inequality.

In particular a triple of consecutive zeros has an algebraic center
with all complex conjugates of modulus less than 1. Such a center
cannot be an algebraic integer. Its norm would force it to be zero,
whereas $F(1)\ne0$ by [the integer case](RectangularBoxFixedValues.md#two-integer-entries).
This does not rule out general nonintegral centers.

### Denominators and half-integers

For algebraic $t$ in the disc, suppose $v_\ell(t)\lt 0$ at some
place over a prime $\ell\ne p$. For rational $t$ this means that
$\ell$ divides the reduced denominator. If the subset sums divisible by
$\ell$ form a nonempty list whose signs are all the same,
**at most two** translates are zeros. Indeed every factor
$pk(t+j)+m$ in (1) has $\ell$-adic valuation at least $v_\ell(t)$,
strictly greater precisely for $\ell\mid k$. The common lower bound
cancels from the signed sum by the degree formula in Section 2.
So $v_\ell Q(t+j)$ has the same strict sign for every integer $j$,
contradicting the product equality in (6).

In the coset $1/2+\mathbb Z$ there is at most **one positive zero**.
If at least two of $x,y,z,-S$ are even, the
[two-integer exclusion](RectangularBoxFixedValues.md#two-integer-entries)
rules out the entire coset. The number of even entries is even since
the four sum to zero. In the remaining case all four are odd, so
exactly the three pair sums are even. Apply the preceding test with
$\ell=2$ and use the evenness of $F$. Two distinct positive zeros
would give four distinct translates.

## 4. Elementary values and rational rank

Let $E$ be the [elementary field](RectangularBoxElementaryValues.md#1-precise-expression-class)
in $\mathbb C_p$, closed under algebraic extensions, convergent
exponentials and logarithms of units. The additive quotient
$\mathbb C_p/E$ is a rational vector space.

**Theorem.** If $t\notin E$ is on the closed unit disc, then for
distinct integers $n_1,\ldots,n_N$,

```math
\dim_{\mathbb Q}\operatorname{span}_{\mathbb Q}
   \{F(t+n_i)+E:1\le i\le N\}\ \ge\ N-2.
\tag{8}
```

In particular at most two values in the entire coset can belong to
$E$. This last implication also follows from (6) by exponentiating.

To prove (8), take the space of rational vectors $r$ satisfying
$\sum_i r_i F(t+n_i)\in E$. The map
$r\mapsto(\sum_i r_i,\sum_i n_i r_i)$ is injective on this space.
Indeed a nonzero vector in the kernel, after clearing denominators,
would give a nonzero integer Laurent polynomial
$A(X)=\sum_i r_i X^{n_i}$ divisible by $(X-1)^2$.
Write $A(X)=(X+X^{-1}-2)\sum_j b_j X^j$ with integral $b_j$.
Then $\log_p R(t)=\sum_i r_i F(t+n_i)\in E$ for (2).
Exponentiation converges since $R(t)\in1+p^2\mathcal O_{\mathbb C_p}$,
so $R(t)\in E$. By nonconstancy, $t$ is algebraic over $E$ and
therefore in $E$, a contradiction. The relation space has
dimension at most two, proving (8).

### A precision bound

For $t\in\mathbb Z_p$ fix any triple $a\lt b\lt c$ and use the
[expression size](RectangularBoxElementaryValues.md#4-the-unbounded-criterion)
$C_p(w,n)$. There are constants $h\ge0$ and $K\ge1$ depending
on the fixed data, including $t$, such that for all large $n$,

```math
C_p(t,n-h)\le K\left(1+\sum_{j\in\{a,b,c\}}C_p(F(t+j),n)\right).
\tag{9}
```

When $t\in E$ the left side is bounded. Otherwise let $R=A/B$
be the product from (6) with $A,B\in\mathbb Z[X]$ and $B(t)\ne0$.
Put $y=R(t)$. Both $t$ and $y$ are transcendental over $\mathbb Q$
by (2). Thus $P_y=A-yB$ has degree $M=\max(\deg A,\deg B)$ and a
simple root $t$, since the nonzero rational function $R'$ cannot
vanish there. Let $h=v_p(P_y'(t))$.

Take term outputs matching the three values to precision $n$.
Apply the integer linear combination (6), then exponentiate to
get $y'$ with $v_p(y'-y)\ge n$. This costs a fixed multiple of
the input sizes plus a constant. For $n\ge2$ the combination is
divisible by $p^2$, so two division gates followed by the normalized
exponential gate and rescaling suffice. For $n\gt 2h$ Hensel's lemma
in the finite extension containing the outputs gives a root $t'$
of $P_{y'}$ with $v_p(t'-t)\ge n-h$.

Write $L(y)$ for the leading coefficient of $P_y$ and
$q=v_p(L(y))$. For $n\gt q$ the monic polynomial

```math
p^{qM}P_{y'}(X/p^q)/L(y')
```

has integral coefficients. Each lower coefficient is obtained by
multiplying the corresponding coefficient of $P_{y'}$ by
$p^{q(M-i-1)}$ in degree $i$ and dividing by the unit $L(y')/p^q$.
These require only a fixed number of copies of the term for $y'$
and fixed arithmetic operations. Since $R$ has at least two distinct
zeros (the extreme left and right ones), $M\ge2$. The root gate
includes $p^qt'$, and $q$ division gates recover $t'$. This proves (9). It transfers
a complexity bound between fixed inputs. It supplies no growth
estimate for a particular box root.
