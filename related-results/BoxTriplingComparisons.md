# When two box counts agree to higher order

The [1 × 3 × 4 box](RectangularBoxesAt3.md) has tripling exponent
$4r+1$ at every level. Divide each count by the cube of the
preceding count. When we compare the resulting quotients for two
regions, the first term can cancel. With four dents we get $6r+1$.
With three dents we can cancel a second term and get $8r+4$.

> **Complete unchecked proof draft.** These are structural follow-ons to
> [RECTBOX-3](../RESULT_INDEX.md#rectbox-3--exact-valuations-for-rectangular-boxes-at-3).
> The counts and the positive braid interpretation use the
> [standard inputs below](#sources). Independent mathematical review
> and priority checks remain open. The finite-difference result is for
> odd primes only. The braid counterexample concerns one specific
> counting rule.

For a prime $p$, $r\ge1$ and positive sequences $X,Y$, define

```math
Q_r(X)=\frac{X_r}{X_{r-1}^p},\qquad
C_r(X,Y)=X_rY_{r-1}^p-Y_rX_{r-1}^p.
```

We use $v_p(p)=1$ and $v_p(0)=+\infty$. Write $P(a,b,c)$ for the
number of plane partitions in an $a\times b\times c$ box. At $p=3$ set
$h=3^r$, including $h=1$ for the initial counts. Define

```math
M_r=P(h,3h,4h),\qquad F_r=P(h,h,4h)^2P(h,h,6h).
```

| Claim | Result for every positive level unless specified |
| --- | --- |
| [Four dents](#four-dents) | $v_3(C_r(F,M))=6r+1$. Each separate difference from the previous cube has order $4r+1$. |
| [Three dents](#three-dents) | $v_3(C_r(L(7,7),L(2,11)))=8r+4$ for the two gap pairs defined below. |
| [Finite differences](#finite-differences) | An alternating product of boxes has exact slope $2m+2$ at 3 for every $m\ge1$. The proof gives an equality criterion at every odd prime. |
| [Braid counterexample](#braid-counterexample) | Tripling the three-strand half-twist and height one gives $22{,}475{,}980\not\equiv 6^3\pmod3$. |

Run the [standalone checker](../verification/related/verify_box_tripling_comparisons.py)
from the repository root with Python 3.10 or newer.

```sh
python3 verification/related/verify_box_tripling_comparisons.py
```

## The common product

In this section let $p$ be any odd prime and $h=p^r$. For $d\ge1$ an
integer, put

```math
R_h(d)=\prod_{0\le u,v\lt h}(hd+v-u),\qquad
H_h(d)=\frac{R_h(d)}{R_h(1)}=P(h,h,(d-1)h).
```

The last equality is MacMahon's product with one index reversed.
For strictly increasing positive integer positions $s_1,\ldots,s_n$,
replace each $s_i$ with the consecutive positions $h(s_i-1)+1,\ldots,hs_i$.
For a geometric model, take the upper half of a lattice hexagon with
sides $b,nh,nh,b,nh,nh$ clockwise from the top. Choose $b$ large
enough that $b+nh\ge hs_n$. Remove upward unit triangles at the
expanded positions from left to right along the base. The
Cohn–Larsen–Propp formula counts lozenge tilings by a Vandermonde
product divided by the same product on $1,\ldots,nh$. Within-block
differences cancel, leaving

```math
T_h(s_1,\ldots,s_n)=\prod_{i\lt j}\frac{R_h(s_j-s_i)}{R_h(j-i)}.
```

### Removing the previous level

Let $X_r=\prod_d R_h(d)^{n_d}$ for finitely supported integers $n_d$
with $\sum_d n_d=0$. Split $u,v$ by residue modulo $p$. The terms with
$p\mid v-u$ contribute $p^{p(h/p)^2}R_{h/p}(d)^p$ to $R_h(d)$.
Each remaining pair of differences $\pm j$ contributes
$(-j^2)^{h-j}(1-h^2d^2/j^2)^{h-j}$. The factors independent of $d$
cancel, so, with $I_h=\{1\le j\lt h:p\nmid j\}$,

```math
Q_r(X)=\prod_d U_h(d)^{n_d},\qquad
U_h(d)=\prod_{j\in I_h}(1-h^2d^2/j^2)^{h-j}.
```

In particular $Q_r(X)\equiv1\bmod p^2$ and
$v_p(X_r)=p^r v_p(X_0)$. For two such products this gives the
normalization needed when either seed is divisible by $p$.

```math
\begin{aligned}
Q_r(X/Y)-1&=\frac{C_r(X,Y)}{Y_rX_{r-1}^p},\\
v_p(C_r(X,Y))&=v_p(Q_r(X/Y)-1)+p^r(v_p(X_0)+v_p(Y_0)).
\end{aligned}
```

### A weighted sum over units

For $k\ge1$ put $A_k=\sum_{j\in I_h}(h-j)j^{-2k}$ and $e=v_p(2k+1)$.
We will use

```math
v_p(A_k)\ge 2r-1+e,\qquad
\text{with equality exactly when }(p-1)\mid 2k.
```

Add the sum indexed by $j$ to its reindexing by $h-j$. For $x=h/j$
the combined summand is $j^{1-2k}(x-1+(1-x)^{-2k})$. The constant
term vanishes. For $\ell\ge2$ the coefficient is

```math
\binom{2k+\ell-1}{\ell}
=\frac{2k(2k+1)}{\ell(\ell-1)}\binom{2k+\ell-1}{\ell-2}.
```

At most one of $\ell,\ell-1$ can be divisible by $p$. Since $p^{\ell-1}>\ell$ for odd $p$,
$v_p(\ell(\ell-1))\le\ell-2$. Thus every term of degree
at least two has valuation at least $2r+e$. We get

```math
2A_k\equiv(2k+1)h\sum_{j\in I_h}j^{-2k}\pmod{p^{2r+e}}.
```

Inversion permutes the units modulo $h$. To sum their $2k$-th powers,
lift each unit $u$ modulo $p^{r-1}$ to $u+tp^{r-1}$ for
$0\le t\lt p$ when $r\ge2$. The linear terms sum to zero modulo $p^r$
and higher terms vanish separately. Induction gives

```math
\sum_{j\in I_h}j^{-2k}\equiv
p^{r-1}\sum_{u=1}^{p-1}u^{2k}\pmod{p^r}.
```

The last sum is $-1$ modulo $p$ when $(p-1)\mid2k$, and zero
otherwise by cyclicity. This proves the assertion. At 3 we have
the more precise residues

```math
A_1\equiv h^2\pmod{3h^2},\quad
A_2\equiv 5h^2/3\pmod{h^2},\quad
A_3\equiv 7h^2/3\pmod{h^2}.
```

## Four dents

Take $p=3$. Splitting the length $3h$ in MacMahon's product into
three intervals of length $h$ gives $M_r=T_h(1,2,3,8)$. Reading off
the gaps gives $F_r=T_h(1,3,6,8)$. Here are the six distances in each
case, with multiplicities.

| Positions | Distances | Sum of squares | Count at $h=1$ |
| --- | --- | ---: | ---: |
| Reference $1,2,3,4$ | $1,1,1,2,2,3$ | 20 | 1 |
| $M$ from $1,2,3,8$ | $1,1,2,5,6,7$ | 116 | 35 |
| $F$ from $1,3,6,8$ | $2,2,3,5,5,7$ | 116 | 175 |

For either sequence write $E_k=\sum_d n_d d^{2k}$. We have $E_1=96$
and $3\mid E_2$ since $d^4\equiv d^2\bmod3$. Expand $U_h(d)$ by
choosing one or two factors from the product with repetitions.
The linear coefficient in $h^2d^2$ is $-A_1$, and the quadratic
coefficient is $(A_1^2-A_2)/2$. In particular $U_h(d)-1$ is divisible
by $h^4$, so products of two such differences vanish modulo $h^6$,
also when forming inverses. Consequently

```math
Q_r(X)-1\equiv -h^2 A_1 E_1+
\frac{h^4}{2}(A_1^2-A_2)E_2\pmod{h^6}.
```

The first term has order $4r+1$ and the second has order at least
$6r$. Both seeds are units, proving the separate orders.

For $W=F/M$ the common factors cancel, leaving

```math
W_r=\frac{R_h(2)R_h(3)R_h(5)}{R_h(1)^2R_h(6)}.
```

The identical sums of squares remove the linear term. The next
coefficient and its sign follow from

```math
(1-4z)(1-9z)(1-25z)-(1-z)^2(1-36z)=288z^2(1-3z).
```

At $z=h^2/j^2$ divide by $(1-z)^2(1-36z)$, a unit equal to
$1\bmod h^2$. Since $9\mid288$, the local ratio is $1+288z^2$
modulo $9h^6$. Products of two corrections vanish at this precision.
Multiplying with multiplicities $h-j$ gives

```math
Q_r(F/M)-1\equiv288h^4A_2\equiv480h^6\equiv3h^6\pmod{9h^6}.
```

Hence **$v_3(C_r(F,M))=6r+1$ for every $r\ge1$**. At level one,
$M_1=217{,}233{,}856{,}319{,}480$ and
$F_1=1{,}701{,}483{,}029{,}206{,}760{,}800{,}000$. The cross difference is
$72{,}949{,}920{,}639{,}541{,}157{,}086{,}875{,}000$.

### How the second region arose

Let $S(h,c)$ count transpose-symmetric plane partitions in an
$h\times h\times c$ box. The symmetric product runs over $i\le j$
in MacMahon's square product. Squaring leaves one extra diagonal,
so $B_r=P(h,h,4h)S(h,6h)$ satisfies

```math
B_r^2=G_h F_r,\qquad
G_h=\prod_{i=1}^h\frac{6h+2i-1}{2i-1}
=\frac{\Gamma(4h+1/2)\Gamma(1/2)}{\Gamma(3h+1/2)\Gamma(h+1/2)}
=\frac{\binom{8h}{2h}}{\binom{4h}{h}}.
```

This also identifies $B_r$ with the type-$B$ dimension for
$SO(4h+1)$ of highest weight $((2h)^h,h^h)$, where exponents denote
repetition. To see this, apply $t\mapsto2t-8h-1$ to the expanded dent
positions and **$t\mapsto2t-4h-1$** to the consecutive reference
positions. Each translation preserves differences, and the common
factor of two cancels. The images are $\pm X$ and $\pm Y$, where
$X$ comprises the odd integers in $(2h,4h)\cup(6h,8h)$ and $Y$ the
odds in $(0,4h)$. With $\Delta$ denoting the increasing Vandermonde
product and $X^2$ the squared entries,

```math
F_r=\frac{\Delta(\pm X)}{\Delta(\pm Y)}
=G_h\left(\frac{\Delta(X^2)}{\Delta(Y^2)}\right)^2,\qquad
G_h=\frac{\prod_{x\in X}x}{\prod_{y\in Y}y}.
```

Indeed each reflected pair contributes $2x$ and each pair of distinct
positive entries contributes $(x^2-y^2)^2$. Thus
$B_r=G_h\Delta(X^2)/\Delta(Y^2)$, the odd orthogonal Weyl formula
with doubled shifted weights $X$ and doubled Weyl vector $Y$.

The correction matters for tripling. Both $B_0$ and $M_0$ equal 35.
At $r\ge1$,
reflecting $(i,j)$ to $(h+1-j,h+1-i)$ preserves $i\le j$ and pairs
$i+j-1=h\pm s$ for $0\lt s\lt h$. At height $(d-1)h$ the paired factor
is $(1-d^2(h/s)^2)/(1-(h/s)^2)\equiv1\bmod9$. On the antidiagonal
the full square has $h$ factors of 5 and the symmetric triangle has
$(h+1)/2$ factors of 7. Thus $B_r\equiv5^h7^{(h+1)/2}\equiv5\bmod9$ since
$h\equiv3\bmod6$. The previous cube is always $8\bmod9$. Hence
$v_3(B_r-B_{r-1}^3)=1$.

## Three dents

Still take $p=3$. For positive integer gaps $a,b$ let

```math
L_r(a,b)=T_h(1,1+a,1+a+b),\quad
N=a^2+ab+b^2,\quad D=[ab(a+b)]^2.
```

The three distances $a,b,a+b$ are the positive roots of type $A_2$
evaluated at simple-root coordinates $a,b$. The initial count is
$ab(a+b)/2$. Use primes for a second pair of gaps and write
$W_r=L_r(a,b)/L_r(a',b')$.

**If $N=N'$ and $D\ne D'$, then**

```math
v_3(Q_r(W)-1)=8r-1+v_3(D-D').
```

Indeed the reference factors cancel. The remaining local polynomial
has a special form.

```math
(1-a^2z)(1-b^2z)(1-(a+b)^2z)=(1-Nz)^2-Dz^3.
```

Equal norms therefore cancel both the linear and quadratic terms.
At $z=h^2/j^2$ the primed polynomial is a unit congruent to 1 modulo
$h^2$. Subtract 1 from the local ratio to get $-(D-D')z^3$ modulo
$(D-D')h^8$ in $\mathbb Z_3$. Multiplying with multiplicities $h-j$ gives

```math
Q_r(W)-1\equiv -(D-D')h^6 A_3\pmod{(D-D')h^8}.
```

The term shown has valuation $v_3(D-D')+8r-1$, one below the error.
If $D=D'$ as well, the two polynomials agree and the defect vanishes.

### Sharp orders and the starting counts

If $3\nmid N$, then $a\not\equiv b\bmod3$. One of $a,b,a+b$ vanishes
modulo 3, so both $D$ and $D'$ are divisible by 9. If $3\mid N$,
write $a=b+3t$. Then $N=3(b^2+3bt+3t^2)$. If $9\mid N$ both gaps
are multiples of 3, hence $3^6$ divides both $D$ and $D'$.

The remaining case $v_3(N)=1$ is exactly the case of unit seeds.
Use the identity

```math
4N^3-27D=((a-b)(2a+b)(a+2b))^2.
```

After dividing the three factors by 3 one gets $t,b+2t,b+t$.
At least one vanishes modulo 3 since $b$ is a unit. Thus $3^8$
divides $4N^3-27D$. Subtract the primed version to get
$3^5\mid D-D'$. This proves a universal lower bound $8r+1$ on the
normalized order and a stronger bound $8r+4$ for unit seeds.

| Gaps | $N$ | Seeds | $v_3(D-D')$ | $v_3(Q_r(W)-1)$ |
| --- | ---: | --- | ---: | ---: |
| $(5,6)$ and $(1,9)$ | 91 | 165 and 45 | 2 | $8r+1$ |
| $(7,7)$ and $(2,11)$ | 147 | 343 and 143 | 5 | $8r+4$ |

In the second row $D-D'=388800=3^5\cdot1600$. Using the residue
of $A_3$ gives $Q_r(W)-1\equiv-3^{8r+4}\pmod{3^{8r+5}}$.
Both seeds are units, so **$v_3(C_r(L(7,7),L(2,11)))=8r+4$**.
In the first row clearing denominators adds $3^r(1+2)$ to the order.
This distinction matters already at the first step.

## Finite differences

Fix an odd prime $p$ and an integer $m\ge1$. With $h=p^r$, set

```math
J_r=\prod_{j=0}^{2m}H_h(1+pj)^{(-1)^j\binom{2m}{j}},\qquad
b=(2m+2)r+2m-1+v_p\left(\frac{(2m+1)!}{m}\right).
```

Then **$v_p(Q_r(J)-1)\ge b$, with equality if and only if
$(p-1)\mid 2m$**. Equivalently take the even-index product over
the odd-index product. The corresponding integer cross difference
has the same order since every $H_1(1+pj)=1+pj$ is a unit.
For $p=3$ and $m=1,2,3,4$ the exact orders are respectively
$4r+2,6r+4,8r+6,10r+11$.

### The first surviving power

The exponents sum to zero, so the factors $R_h(1)$ cancel. Each
factor in the unit product belongs to $1+p^2\mathbb Z_p$. There
the $p$-adic logarithm converges and $v_p(\log(1+x))=v_p(x)$
because every higher term has strictly larger valuation. Thus

```math
\log Q_r(J)=-\sum_{k\ge1}\frac{h^{2k}}{k} A_k E_k,\qquad
E_k=\sum_{j=0}^{2m}(-1)^j\binom{2m}{j}(1+pj)^{2k}.
```

This is a forward difference of order $2m$, so $E_k=0$ for $k\lt m$.
For $k\ge m$, iterate $f(x+1)-f(x)=\int_0^1 f'(x+u)\,du$ to obtain
the rational polynomial identity

```math
E_k=p^{2m}\frac{(2k)!}{(2k-2m)!}
\int_{[0,1]^{2m}}\left(1+p\sum_i u_i\right)^{2k-2m}du.
```

The integral is rational and equals 1 modulo $p$. Each nonconstant
monomial integrates to an integer multinomial coefficient times
$\prod_i p^{e_i}/(e_i+1)$. For a positive $e_i$ we have
$p^{e_i}>e_i+1$, so its factor has positive valuation. In particular
$E_m=p^{2m}(2m)!$. The [weighted sum](#a-weighted-sum-over-units)
at $k=m$ gives order at least $b$ for the first term, exactly $b$
when $(p-1)\mid2m$ and strictly higher otherwise.

### Bounding every later term

For $k=m+j$ with $j\ge1$, the same lower bound for $A_k$ and the
exact order of $E_k$ give

```math
\begin{aligned}
v_p(h^{2k}A_k E_k/k)-b
&\ge 2rj-v_p((2j)!)+v_p\left(\prod_{i=2m+2}^{2k+1}i\right)
-v_p(k)+v_p(m)\\
&\ge 2rj-v_p((2j)!)\ge(2r-1)j+1.
\end{aligned}
```

The product contains $2k$, and Legendre's formula gives
$v_p((2j)!)\lt 2j/(p-1)\le j$. The excess is positive and tends
to infinity. This proves the equality criterion without assuming that
the first term controls the answer when its order exceeds $b$.
For instance $p=5,m=r=1$ has order 6 against the bound 5.
The proof excludes $p=2$.

## Braid counterexample

Use the positive braid monoid with the usual Artin relations. A simple
braid has at most one crossing between each pair of strands. Let
$Z_c(\beta)$ count weakly increasing $c$-tuples of positive left divisors
of a simple braid $\beta$, ordered by left divisibility. The identity
and $\beta$ are allowed, with neither required. Replace each strand by
three parallel copies without internal twists, obtaining $\beta^{[3]}$,
and replace $c$ by $3c$.

For a positive exchange of two ordered bundles of sizes $a,b$, divisors
are the shuffles preserving both internal orders. Indeed the bottom
order determines a simple braid. Undoing a final crossing removes an
adjacent descent, and every adjacent descent can be removed by taking
a reduced expression ending in that crossing. For two bundles the
crossed pairs form Ferrers diagrams in an $a\times b$ rectangle, and
each diagram determines the shuffle by its boundary path. Inclusion
corresponds to left divisibility. Counting how many diagrams of a
chain contain each cell gives a plane partition, with level sets as
inverse. Thus $Z_c=P(a,b,c)$ and this operation triples all three sides.

### The half-twist

Take $\Delta_3=\sigma_1\sigma_2\sigma_1=\sigma_2\sigma_1\sigma_2$
and $c=1$. All six permutations give divisors. After tripling, label
the three bundles 1, 2 and 3. The bottom word is $333222111$.
The interval consists of all $9!/(3!)^3=1680$ shuffles of $111222333$.
Each is reachable by sorting toward the bottom word using adjacent
ascents and then reversing that path.

For each middle word $w$, let $\ell(w)$ count the words weakly below it.
Reversing a word reverses the order, so its upper interval has size
$\ell(\mathrm{rev}(w))$. To count lower words, choose the letter in
position $i$ that moves to the front. Every preceding letter must be
strictly larger. This is sufficient because we can move that letter
left first, then reorder the remaining letters by the same rule.
Equal letters retain their internal order, so the choices are disjoint.
With $w_{\widehat i}$ denoting deletion, this gives

```math
\ell(\varnothing)=1,\qquad
\ell(w)=\sum_{i:\ w_j>w_i\ \mathrm{for\ all}\ j\lt i}\ell(w_{\widehat i}).
```

Here is the full finite calculation in Python.

```python
from functools import cache
from itertools import permutations

@cache
def lower(w):
    if not w:
        return 1
    return sum(lower(w[:i] + w[i+1:]) for i, x in enumerate(w)
               if all(y > x for y in w[:i]))

words = set(permutations("111222333"))
assert len(words) == 1680
assert sum(lower(w) for w in words) == 326162
assert sum(lower(w) * lower(w[::-1]) for w in words) == 22475980
```

Consequently

```math
Z_3(\Delta_3^{[3]})=22{,}475{,}980\equiv1\pmod3,\qquad
Z_1(\Delta_3)^3=6^3\equiv0\pmod3.
```

This disproves the extension to **all** simple braids under this
operation, even modulo 3. The two words for the half-twist still
give the same braid and the same count.

## Checks and review questions

The [checker](../verification/related/verify_box_tripling_comparisons.py)
uses exact arithmetic. It checks the two leading residues through
$r=5$ and reconstructs expanded Vandermondes through $r=3$.
It compares 252 pairs of counts across three levels for gaps up to
35. For the weighted sums it tests $1\le k\le27$ and $1\le r\le3$
at $3,5,7,11,13$. For finite differences it starts with MacMahon's
binomial products. At 3 it takes $m=1,\ldots,27$ and $r=1,\ldots,4$.
At the other four primes it takes $m=1,\ldots,21$ and $r=1,2$.
Of these 276 tests, 156 attain the bound and 120 exceed it.
The braid check independently constructs every lower interval.

| $r$ | $v_3(M_r-M_{r-1}^3)$ | $v_3(C_r(F,M))$ | $v_3(C_r(L(7,7),L(2,11)))$ |
| ---: | ---: | ---: | ---: |
| 1 | 5 | 7 | 12 |
| 2 | 9 | 13 | 20 |
| 3 | 13 | 19 | 28 |
| 4 | 17 | 25 | 36 |
| 5 | 21 | 31 | 44 |

For an independent audit, check these points first.

1. Does removing the previous level give exactly $p$ copies of the smaller product? Track constants also for negative exponents.
2. Do the local remainders stay negligible after summation? Check the leading digits $+1$ and $-1$ at the two claimed orders and the nonunit example.
3. Does the weighted sum retain enough precision when $p\mid 2k+1$? Check the logarithmic tail also for $p\mid k$.
4. Does each lower word in the braid calculation have exactly one first-letter choice? Compare with direct enumeration by adjacent descents.

## Sources

- [Rectangular boxes at 3](RectangularBoxesAt3.md) and [individual box valuations](RectangularBoxValuations.md) give the single-box background. Here the comparison is between two products.
- [Tri Lai and Ranjan Rohatgi, *A shuffling theorem for lozenge tilings of doubly-dented hexagons*](https://arxiv.org/pdf/1905.08311), (1.1) and (1.2), give MacMahon's and Cohn–Larsen–Propp's formulas.
- [David M. Bressoud, *Elementary proof of MacMahon's conjecture*](https://arxiv.org/pdf/math/9712208) gives the symmetric product at $q=1$. [Dibyendu Biswas, Theorem 3.3](https://nyjm.albany.edu/j/2024/30-68v.pdf#page=6) gives the Weyl formula.
- [Luis Paris, *Artin groups and related spaces*](https://www.math.uni-bielefeld.de/~baumeist/summerschool2021/res/pdf/AbstractParis.pdf) gives the presentation. [Patrick Dehornoy, *Garside and quadratic normalisation*](https://dehornoy.lmno.cnrs.fr/Surveys/Diq.pdf#page=6) describes the simple positive braids.
