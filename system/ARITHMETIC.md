# What survives when A183068 meets a box?

[Guide](README.md) · [Eñe coordinates](ENE.md) · [Geometry](GEOMETRY.md) · [Claim index](../RESULT_INDEX.md#eñe-products-and-shtukas)

**Result for review.** The eñe product of A183068 with a box-count series has positive integral primitive cycle counts. For the unit cube and the $1\times3\times4$ box their exact 3-adic orders at indices $3^r$ are respectively **zero and one** for every $r\ge1$. Both boxes have the same powered exponent $4r+1$. The gap comes from a term we can calculate.

These are deductions and proof drafts based on the [original proof](../PROOF.md), [higher Dold criterion](../related-results/JacobianCollisionEulerOrbitBridge.md#theorem-1) and [box results](../CITATIONS.md#a352656-and-arbitrary-rectangular-boxes). Independent review and priority checks remain open. Run `python3 verification/verify_ene_shtukas.py` for exact examples and boundary tests.

## Two coordinate systems

For integer counts $x_n$ indexed by $n\ge1$, write

```math
H_x(T)=\exp\left(-\sum_{n\ge1}x_nT^n/n\right)
=\prod_{n\ge1}(1-T^n)^{b_n(x)},\qquad
b_n(x)=\frac1n\sum_{d\mid n}\mu(n/d)x_d.
```

The sign makes $g_n(H_x)=x_n$. We start over $\mathbb Q$. A sequence has depth at least $h$, for integer $h\ge1$, if $p^{hr}$ divides $x_{up^r}-x_{up^{r-1}}$ for all primes $p$, all $u\ge1$ with $p\nmid u$ and all $r\ge1$. The [Dold criterion](../related-results/JacobianCollisionEulerOrbitBridge.md#theorem-1) says exactly that $b_n(x)\in n^{h-1}\mathbb Z$ for all $n$. Indeed pair divisors with and without the last factor of $p$ in the Möbius sum. Conversely sum $d b_d(x)$ over the divisors gained at the last step. This also proves integrality of $H_x$ under the bound.

For a fixed prime the [marked graph](ENE.md#a-graph-that-records-the-difference) instead gives

```math
c_{p,up^r}=\sum_{d\mid u} d b_{dp^r}(x).
```

In particular $c_{p,p^r}=b_{p^r}(x)$. The equality at pure prime powers is why we can measure the following experiment in either coordinate system.

Let $z_n=x_n y_n$. Then $H_z=H_x\star H_y$ and

```math
\boxed{b_N(z)=\sum_{\operatorname{lcm}(i,j)=N}\gcd(i,j)b_i(x)b_j(y).}
```

To prove it, sum $N$ times the right side over $N\mid n$. Each pair $i,j\mid n$ occurs once and $\operatorname{lcm}(i,j)\gcd(i,j)=ij$. This gives $x_n y_n$, so inversion proves the formula. If both inputs satisfy depth $h$, then $(ij)^{h-1}$ is a multiple of $N^{h-1}$ in every term. This argument includes $2$ without dividing by a nonunit. At $N=2$ the three terms have weights $1,1,2$.

## Two different Frobenius comparisons

Let $A(n)$ be [A183068](../PROOF.md) and $B(n)=P(na,nb,nc)$ for a fixed box of positive integer sides $a,b,c$. On an index ray write $X_r=X(up^r)$, with $p\nmid u$, and use $v_p(p)=1$. The two comparisons have different denominators in the group of series under ordinary multiplication.

| Input | Series | Ghost at $up^{r-1}$ | Provenance |
| --- | --- | --- | --- |
| $A$ | $F_pH_A/H_A$ | $A_r-A_{r-1}$ | [Divisible by $p^{2r}$](../PROOF.md) |
| $B$ | $F_pH_B/H_B^{\star p}$ | $B_r-B_{r-1}^p$ | [Divisible by $p^{4r}$](../related-results/RectangularBoxFourthPower.md) |
| $B$ | $F_pH_B/H_B$ | $B_r-B_{r-1}$ | Divisible by $p^r$ by the argument below |

Here $F_p$ shifts the ghost index. The displacement $D_p(H)=H(T^p)/H(T)^p$ used to extract $c_{p,m}$ is yet another series. The superscript without a star denotes ordinary multiplication. On a single ghost the powered difference is also visible directly as

```math
\frac{[B_r]}{[B_{r-1}]^{\star p}}-1
=-\frac{(B_r-B_{r-1}^p)T}{1-B_{r-1}^pT},\qquad [b]=1-bT .
```

**Ordinary integrality for boxes.** Set $E_r=B_r-B_{r-1}^p$ and $\Delta_r=B_r-B_{r-1}$. The [fourth-power result](../related-results/RectangularBoxFourthPower.md) applies to the starting box scaled by $u$. At $r=1$, Fermat and $p\mid E_1$ give $p\mid\Delta_1$. For $r\ge2$,

```math
\Delta_r=B_{r-1}^p-B_{r-2}^p+E_r-E_{r-1}.
```

The last two terms vanish modulo $p^r$ since $4(r-1)\ge r$. If $p^{r-1}\mid x-y$, the factor $\sum_{j=0}^{p-1}x^jy^{p-1-j}$ is zero modulo $p$. Thus the first difference also vanishes modulo $p^r$ by induction. This works at $2$ because $x+y$ is even. For the unit cube, $20-2=18$ has order one at $2$, while $20-2^2=16$ has order four. We use integer counts throughout, avoiding the [all-odd quotient exception](../related-results/RectangularBoxFourthPower.md#the-theorem).

Consequently $H_B$ is integral. For $A$ the stronger conclusion $n\mid b_n(A)$ holds, and $b_2(A)=1610$ shows the bound is sharp at the first binary step.

## An exact mixed valuation at three

Take $u=1$, $p=3$, $3\nmid B_0$ and assume $s=v_3(B_0^3-B_0)\in\lbrace 1,2\rbrace$. Put $Z(n)=A(n)B(n)$. Then for every $r\ge1$,

```math
\boxed{\quad
\frac{b_{3^r}(Z)}{3^{s-1}}\equiv
26\frac{B_0^3-B_0}{3^s}\pmod3,\qquad
v_3(b_{3^r}(Z))=s-1 .
\quad}
```

**Proof.** The [tripling bound](../related-results/RectangularBoxesAt3.md#exact-result) gives $3^{4r+1}\mid E_r$. The first step therefore satisfies $\Delta_1/3^s\equiv(B_0^3-B_0)/3^s\bmod3$. All $B_j$ are units. At $r\ge2$, write $x=B_{r-1}$ and $y=B_{r-2}$. Since $3\mid x-y$,

```math
x^2+xy+y^2=3y^2+3y(x-y)+(x-y)^2\equiv3\pmod9 .
```

The error $E_r-E_{r-1}$ vanishes modulo $3^{s+r}$ because $4(r-1)+1\ge s+r$. Thus the recurrence preserves the nonzero leading digit,

```math
\Delta_r/3^{s+r-1}\equiv\Delta_{r-1}/3^{s+r-2}\pmod3.
```

Now $A_r\equiv26\bmod3$. The difference $A_r-A_{r-1}$ is divisible by $3^{s+r}$ since $2r\ge s+r$ for $r\ge2$. At $r=1$ we use $606500-26=27\cdot22462$. Substitute into

```math
3^r b_{3^r}(Z)=A_r\Delta_r+B_{r-1}(A_r-A_{r-1})
```

and reduce after division by $3^{s+r-1}$. This gives the stated digit, which is nonzero. The argument makes no assertion for $s>2$ or nonunits.

| Starting box | $B_0$ | $B_1$ | $v_3(E_r)$ | $v_3(\Delta_r)$ | $b_3(Z)$ | $v_3(b_{3^r}(Z))$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| $1\times1\times1$ | 2 | 980 | $4r+1$ | $r$ | 198,123,316 | 0 |
| $1\times3\times4$ | 35 | 217,233,856,319,480 | $4r+1$ | $r+1$ | 43,917,444,619,254,873,030 | 1 |

Both normalized mixed digits equal $1\bmod3$. In particular, even for the second box the mixed difference has order $r+1<2r$ once $r>1$. A powered supercongruence cannot simply be substituted into the ordinary eñe closure law.

## Reading the higher box comparisons

The [four-dent and three-dent problems](../related-results/BoxTriplingComparisons.md) instead compare two **powered** transitions. They give a useful example where an antisymmetric combination has more divisibility than either input.

Work over $\mathbb Q_3$. Give $H_X$ the ghost $X_r$ at $3^r$ for $r\ge0$ and zero elsewhere, and do the same for $Y$. Define

```math
W=\frac{(F_3H_X)\star H_Y^{\star3}}{(F_3H_Y)\star H_X^{\star3}} .
```

Ordinary division subtracts ghosts, hence $g_{3^j}(W)=X_{j+1}Y_j^3-Y_{j+1}X_j^3=C_{j+1}$ and all other ghosts vanish. Suppose $v_3(C_r)=kr+d$ with positive integer $k$ and $d\ge0$. Then

```math
v_3(c_{3,1}(W))=k+d,\qquad
v_3(c_{3,3^j}(W))=v_3((C_{j+1}-C_j)/3^j)=(k-1)j+d\quad(j\ge1).
```

The two orders being subtracted are distinct. All coordinates are therefore integral at three, so the [factorization](ENE.md#where-eñe-enters-the-geometry) puts $W$ in $1+T\mathbb Z_3[[T]]$.

| Inputs in the comparison note | Order of $C_r$ | Order at coordinate 1 | Order at coordinate $3^j$ for $j\ge1$ |
| --- | ---: | ---: | ---: |
| [Four dents, $F,M$](../related-results/BoxTriplingComparisons.md#four-dents) | $6r+1$ | 7 | $5j+1$ |
| [Three dents, gaps $(7,7)$ and $(2,11)$](../related-results/BoxTriplingComparisons.md#three-dents) | $8r+4$ | 12 | $7j+4$ |

The first column of orders comes from the original cancellations in the weighted sums. The two other columns follow by changing coordinates. For the [braid control](../related-results/BoxTriplingComparisons.md#braid-counterexample), even the simple powered congruence fails modulo three, so that comparison requires its own analysis.

## Positive cycle models

For $A$ use the [Laurent polynomial in the original proof](../PROOF.md#optional-structural-interpretation). Make a letter for each monomial occurrence, counting multiplicities. A word contributes to the constant term if its exponent vectors sum to zero. Repeating a word preserves and reflects this property because $\mathbb Z^4$ has no torsion. Grouping the words by least period shows that $b_n(A)$ counts primitive necklaces of length $n$ with zero total exponent. There are 26 distinct zero-step letters. For $n>1$, one letter followed by $n-1$ copies of a different one supplies a primitive necklace.

For $B$ we already know $b_n(B)$ is integral. When $n\ge2$, put $k=\lfloor n/2\rfloor$. View a plane partition as an order ideal in the product of three finite chains. In the $n$-scaled box place two copies of the $k$-scaled box. One takes the first $ka$ positions in the first coordinate and the last $kb$ in the second. The other reverses these choices. Both take the first $kc$ positions in the third. Points from different copies are incomparable. Downward closure embeds pairs of ideals into the large box, since restriction recovers each ideal. Thus $B(n)\ge B(k)^2$. Each proper divisor of $n$ is at most $k$, and the counts increase with the box, so

```math
n b_n(B)\ge B(n)-kB(k)>0
```

by $B(k)\ge k+1$ (use initial segments along one edge). The case $n=1$ is immediate.

Take $b_n$ disjoint cycles of length $n$ for each $n$. The resulting permutation has finitely many fixed points at each iterate. A pair of cycles of lengths $i,j$ gives $\gcd(i,j)$ product cycles of length $\operatorname{lcm}(i,j)$, exactly the eñe formula. This construction is infinite. In fact MacMahon's product gives $B(n)\ge(1+c/(a+b))^{abn^2}$ by bounding each factor $1+nc/(i+j-1)$ from below. Even exponential growth of fixed finite traces would be too slow. [A183068 has a different obstruction](GEOMETRY.md#why-a183068-has-no-fixed-trace-model).
