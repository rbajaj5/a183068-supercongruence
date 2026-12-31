# What a determinant remembers about a shtuka

[Guide](README.md) · [Eñe coordinates](ENE.md) · [Arithmetic](ARITHMETIC.md) · [Transfer matrices](../related-results/LatticeWalkFrobeniusCongruences.md)

**Status** · The examples apply the cited definitions. The growth and transcendence argument below is a proof draft for review. No priority claim is made. Run `python3 verification/verify_ene_shtukas.py` from the repository root for the finite checks.

The polynomial $\det(I-T\Phi)$ records the nonzero eigenvalues of a linear map with multiplicities. **When does geometry supply such a map? Can its traces recover the integers in this repository?** A curve gives an example. The [growth estimate](#why-a183068-has-no-fixed-trace-model) gives an obstruction to the simplest answer for A183068.

## Tensor products on a fiber

Use [Li-Huerta’s left Drinfeld shtuka, slide 7](https://math.mit.edu/~sdlh/notes/shtukas_intro.pdf#page=7). For a smooth projective curve $X/\mathbb F_q$ and base $S$, write $\tau=1_X\times\mathrm{Frob}_{q,S}$. Two maps $x,y\colon S\to X$ mark the **legs**. On $X\times S$ one has vector bundles of equal rank with injections

```math
\mathcal E\xleftarrow{t}\mathcal E'\xrightarrow{j}\tau^*\mathcal E.
```

The cokernels are line bundles on the respective graphs of $x,y$. This is one shtuka with two legs. Away from those graphs $jt^{-1}$ is an isomorphism to the twist.

Take $S=\operatorname{Spec}\mathbb F_{q^m}$ and a point $z\in X(\mathbb F_q)$ away from the legs. The fiber map $A\colon V\to\tau^*V$ returns to the same vector space after $m$ steps because $\tau^m=1$. Put

```math
\Phi_A=(\tau^{m-1})^*A\circ\cdots\circ\tau^*A\circ A,
\qquad D_A(T)=\det(I-T\Phi_A).
```

For a second map $B$ at the same point, pullback commutes with tensor products. Hence $\Phi_{A\otimes B}=\Phi_A\otimes\Phi_B$. Triangularizing over a splitting field gives

```math
D_{A\otimes B}(T)=\prod_{i,j}(1-\alpha_i\beta_jT)
=(D_A\star D_B)(T),
```

where $\alpha_i,\beta_j$ are the two lists of eigenvalues with multiplicities. This proves the eñe identity at every such rational point, even in positive characteristic. The tensor product can change the modification types at the legs.

**Example.** On $\mathbb P^1/\mathbb F_5$ let $t$ include $\mathcal O(-\infty)$ in $\mathcal O$ and let $j$ multiply by $z-b$. Its cokernel is supported at $b$. For $b=0,1$ the two maps at $z=3$ multiply by $3,2$. Their product is $1$ in $\mathbb F_5$, so $(1-3T)\star(1-2T)=1-T$. The map $3(z-2)$ also gives $3$ at this point while moving the finite leg from $0$ to $2$. Even in rank one the fiber polynomial loses the leg position.

## The numerical descent test

[ULAM, Definitions 5.2–5.3](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=14) uses *shtuka over Spec ℤ* for an arithmetic object with a further condition. The object includes real-valued dimensions, Gaussian filtrations with entropy constraints, local lattice models, a product inequality and reductions. For every prime $p$, distinguished subspace $U$ and compatible matrix $M$ over $\overline{\mathbb F}_p$, the condition is

```math
\dim M^{(p)}(\operatorname{red}_p U)=\dim M(\operatorname{red}_p U),
\qquad M^{(p)}=(m_{ij}^p).
```

Restricting the test to $\mathbb F_p$ would make it automatic. For ordinary subspaces $W$ over a perfect field of characteristic $p$, coordinate Frobenius $\phi$ gives $\dim M^{(p)}W=\dim M\phi^{-1}W$. Choosing $\ker M=W$ forces $\phi^{-1}W=W$ if the test always passes. The unique reduced echelon basis is then defined over $\mathbb F_p$. Conversely such a basis gives invariance immediately. This kernel argument requires ordinary subspaces.

**Equal determinants can give opposite answers.** In $K=\mathbb F_4$ take $\theta^2+\theta=1$. Compare the two idempotents

```math
P_a=\begin{pmatrix}1&0\\ a&0\end{pmatrix},
\qquad a\in\lbrace 0,\theta\rbrace.
```

Both have $\det(I-TP_a)=1-T$ and trace $1$ in every positive power. The image $K(1,0)$ descends. For $K(1,\theta)$ the row $(\theta,1)$ gives zero, while squaring the entries of the row gives $\theta^2+\theta=1$. Thus even the full determinant polynomial cannot decide descent of the image in fixed coordinates. This extends [Example 5.5](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=15) by keeping the polynomial fixed.

**Status of existence.** [Theorem 8.7](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=23) reports a route from a tensor lower bound through flats and heights to an arithmetic object. [Theorem 5.6](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=15) then allows **replacement** of the reductions to achieve the displayed test. The [source audit](https://github.com/rbajaj5/shtukas-existence-audit/blob/6d22b4eb4d0f47f9d21f501ab7d493631a83bf7a/Frobenius.md) identifies the existential Lean statement. Its [pinned verification log](https://github.com/rbajaj5/shtukas-existence-audit/blob/6d22b4eb4d0f47f9d21f501ab7d493631a83bf7a/STATUS.md) reports successful export replay and a partial source rebuild. The interpretation as geometry is a separate question. [Section 15](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf#page=44) leaves the functorial comparison open.

## An entropy identity

In the [local matrix experiment](https://github.com/rbajaj5/Langlands-Local-Information/blob/464cf64effe02ad1b0678f360b9f2e0445542d01/PROOF.md#L3-L42), start with three independent uniform $n\times n$ matrices $A,B,C$ over $\mathbb F_p$ and condition on $A+B+C$ being invertible. Every pair has $|\mathrm{GL}_n(\mathbb F_p)|$ completions. Counting independent columns gives the conditional mutual information in nats,

```math
I(A;C\mid B)=-\sum_{j=1}^n\ln(1-p^{-j})=\ln L_p(1,V_n).
```

Here $V_n$ has Frobenius eigenvalues $1,p^{-1},\ldots,p^{1-n}$ with trivial inertia and zero monodromy. Use the usual convention that $0\ln 0=0$. The same number follows from the [one-row objectives of (A5)](https://github.com/rbajaj5/shtukas-existence-audit/blob/6d22b4eb4d0f47f9d21f501ab7d493631a83bf7a/COMPARISON.md#an-exact-one-row-identity-for-the-local-factor). For $0\le t\le1$ and $B_m(t)= -t\ln t-(1-t)\ln(1-t)+(1-t)\ln m$, the maximum occurs at $1/(m+1)$. Taking $m=p^j-1$ gives $B_m(p^{-j})-B_m(0)=-\ln(1-p^{-j})$. This compares the right sides of inequalities. It gives no equality of local indices. At $p=3,j=1$, the increment is $\ln(3/2)$ while the corresponding carry $((1+2)^3-1^3-2^3)/3=6$ vanishes modulo $3$.

## Why A183068 has no fixed trace model

**Proposition · proof for review.** For the [multinomial sum](../PROOF.md#the-theorem) $a(n)$, put $\rho=(2+\sqrt6)^4$. Then

```math
a(n)\asymp \rho^n n^{-2}.
```

Consequently no fixed finite-dimensional matrix in characteristic zero has $\operatorname{tr}(M^n)=a(n)$ for every $n\ge1$. The same obstruction applies to a finite alternating sum of such traces.

**Proof.** Set $u=1/(2+\sqrt6)$ and $v=u^2$. The probability vector $b=(u,u,u,u,v,v)$ sums to one. For the $k$th summand $F(n,k)$ take counts $c=(k,k,k,k,n-k,n-k)$ with total $L=2n+2k$. Since $u^{4k}v^{2(n-k)}=\rho^{-n}$, the multinomial probability of these counts in $L$ trials is exactly $\rho^{-n}F(n,k)$.

Write $x=k/n$, $s(x)=c/L$ and $D(s\Vert b)=\sum_i s_i\ln(s_i/b_i)$, with $0\ln 0=0$. Stirling’s bounds with $0!=1$ give uniformly in $k$

```math
\rho^{-n}F(n,k)\asymp
\frac{\sqrt n}{(k+1)^2(n-k+1)}\exp\big(-L D(s(x)\Vert b)\big).
```

The divergence vanishes only at $x_0=\sqrt{2/3}$, where $s(x_0)=b$. Its second derivative there is $\sum_i s_i'(x_0)^2/b_i>0$. By continuity and compactness the divergence is comparable to $(x-x_0)^2$ on $[0,1]$. Outside a fixed small neighborhood of $x_0$ the sum is exponentially small. Inside, the prefactor is comparable to $n^{-5/2}$ and the exponential lies between two Gaussians of the form $\exp(-C(k-nx_0)^2/n)$ with fixed positive constants. The sum of each Gaussian is of order $\sqrt n$. An integral gives the upper bound, and the terms within $\sqrt n$ of the center give the lower bound. This proves the estimate.

Put $G(T)=\sum_{n\ge1}a(n)T^n$ and $R=1/\rho$. Then $G$ converges uniformly on the closed disk of radius $R$. A rational function of finite Taylor radius has a pole on its boundary, contradicting boundedness. A finite matrix would give the rational series $-TD'(T)/D(T)$ with $D=\det(I-TM)$, and finite sums remain rational. The argument over $\mathbb C$ covers characteristic zero by embedding the finitely generated field of the matrix entries into $\mathbb C$.

## The graph equation is transcendental in these coordinates

**Corollary · proof for review.** Let $H$ have ghosts $a(n)$ in the [determinant convention](ENE.md), and set $D_m(H)=H(T^m)/H(T)^m$. Each of $G,H$ and $D_m(H)$ for $m>1$ is transcendental over $\mathbb C(T)$. This holds also after normalizing the first ghost to one.

Indeed along the real radius $T\uparrow R$ the two-sided estimate gives

```math
TG'(T)=\sum_{n\ge1}n a(n) T^n \asymp -\log(1-\rho T).
```

No function $f$ whose absolute value diverges this slowly can satisfy a polynomial equation $\sum_j P_j(T)f^j=0$. Remove the largest common power of $T-R$ from the polynomial coefficients. Choose the largest $d$ with $P_d(R)\ne0$ and divide by $f^d$. Lower terms tend to zero, and every higher term has a factor $T-R$ which beats any fixed power of the logarithm. This contradicts $P_d(R)\ne0$.

Algebraic functions are closed under differentiation in characteristic zero, by implicit differentiation of the minimal polynomial. Thus $G$ is transcendental, as is $H$ since $-TH'/H=G$. Finally

```math
-T\frac{D_m(H)'}{D_m(H)}=mG(T^m)-mG(T).
```

As $R<1$, the first summand is analytic near $R$. Applying $T(d/dT)$ gives the same logarithmic obstruction in absolute value. Normalization multiplies $H$ and its displacement by nonzero rational factors and adds a rational function to $G$. This proves the corollary.

What survives is quite concrete. The [marked graph](ENE.md#a-graph-that-records-the-difference) exists as a **formal** graph isomorphic to the formal disk via its first coordinate, and [primitive cycles](ARITHMETIC.md#positive-cycle-models) give an infinite permutation model. The obstruction leaves room for a varying family or a coefficient extraction. A geometric proof of [the modulus $p^{2r}$](../PROOF.md) would still have to recover the sequence and explain the second factor of $p^r$.
