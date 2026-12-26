# A uniform rational diagonal for every row of A331562

[Theorem 1](#theorem-1-uniform-determinant-ratio) · [Examples](#2-a-continuant-denominator) · [Later Lean proof](#6-later-work) · [Collatz application](../COLLATZ.md)

How many words use each of the letters $1,\ldots,d$ exactly $k$ times
if neighboring letters can differ by at most one? Write $a_d(k)$ for
this count. With three letters and one copy of each, only $123$ and
$321$ qualify, so $a_3(1)=2$.

[OEIS A331562](https://oeis.org/A331562) arranges these counts in rows,
one for each alphabet size $d$. Peter Bala proposed that for every prime
$p\ge 5$ and all positive integers $d,n,r$,

```math
a_d(np^r)\equiv a_d(np^{r-1})\pmod{p^{3r}}. \qquad (1)
```

The August 2026 argument gives one determinant formula for all rows
and reduces (1) to a coefficient estimate. [Open Math Agents](#6-later-work)
later proved the congruence in Lean.

## 1. The weighted language

Give letter $i$ the weight $x_i$. A word $w=w_1\cdots w_m$ contributes
the product $x^w=x_{w_1}\cdots x_{w_m}$. Let $\mathcal W_m$ be the set
of allowed words of length $m$ on this alphabet. Including the empty
word with weight one gives the generating function

```math
F_d(x)=1+\sum_{m\ge 1}\ \sum_{w\in\mathcal W_m}x^w. \qquad (2)
```

For example, $123$ and $321$ each contribute $x_1x_2x_3$.
Their order disappears in the product, but their multiplicity survives
as the coefficient.

### Theorem 1 (uniform determinant ratio)

For $d\ge 1$, let $A_d$ be the $d\times d$ matrix with a one in position
$(i,j)$ when $|i-j|\le 1$ and a zero otherwise. Let $J_d$ be the matrix
of all ones and $X$ the diagonal matrix with entries $x_1,\ldots,x_d$.

The generating function for the allowed words is

```math
F_d(x)=\frac{\det(I-(A_d-J_d)X)}{\det(I-A_dX)}. \qquad (3)
```

To count words with exactly $k$ copies of every letter, take the
coefficient in which every exponent equals $k$. For $k\ge 0$,

```math
a_d(k)=[x_1^k\cdots x_d^k]\,F_d(x). \qquad (4)
```

**Collatz application.** The [worked example](../COLLATZ.md#where-the-august-method-enters)
uses a residue as the state in place of the last letter. The same
determinant calculation counts words ending in a specified residue class.

### Proof

**Count paths.** Let $\mathbf{1}$ be the column of $d$ ones.
The first letter contributes its weight through the row
$\mathbf{1}^{\mathsf T}X$. Each following transition from $i$ to $j$
contributes $x_j$ if allowed and zero otherwise. This is precisely
entry $(i,j)$ of $A_dX$.

The total weight of words of length $m\ge 1$ is therefore

```math
\mathbf{1}^{\mathsf T}X(A_dX)^{m-1}\mathbf{1}.
```

Sum the geometric series and include the empty word to get

```math
F_d=1+\mathbf{1}^{\mathsf T}X(I-A_dX)^{-1}\mathbf{1}. \qquad (5)
```

**Take the determinant.** Set $B=I-A_dX$, $u=\mathbf{1}$ and
$v^{\mathsf T}=\mathbf{1}^{\mathsf T}X$. The constant term of $B$ is
the identity, so $B$ is invertible over the formal power series ring.
The matrix determinant lemma gives

```math
1+v^{\mathsf T}B^{-1}u
=\frac{\det(B+uv^{\mathsf T})}{\det B}.
```

The left side is (5). On the right, $uv^{\mathsf T}=J_dX$, so

```math
B+uv^{\mathsf T}=I-(A_d-J_d)X.
```

This proves (3). Each exponent in $x^w$ counts occurrences of one
letter, so selecting the monomial $x_1^k\cdots x_d^k$ proves (4).

## 2. A continuant denominator

Write $N_d$ and $D_d$ for the numerator and denominator determinants
in (3). The leading $j\times j$ block of $I-A_dX$ has determinant
$D_j$. Start with $D_0=1$ and $D_1=1-x_1$. Expanding the tridiagonal
determinant along the last row gives, for $j\ge 2$,

```math
D_j=(1-x_j)D_{j-1}-x_{j-1}x_jD_{j-2}. \qquad (6)
```

**Two letters.** Every transition is allowed, so $A_2=J_2$ and

```math
F_2=\frac{1}{1-x_1-x_2}. \qquad (7)
```

The diagonal counts the ways to place $k$ copies of the first letter
among $2k$ positions. Thus $a_2(k)=\binom{2k}{k}$.

**Three letters.** Only the transitions between $1$ and $3$ are
forbidden. Formula (3) becomes

```math
F_3=\frac{1-x_1x_3}
{1-x_1-x_2-x_3+x_1x_3+x_1x_2x_3}. \qquad (8)
```

Its diagonal is [A103882](https://oeis.org/A103882). The first few
coefficients illustrate how the restriction affects the count.

| Copies of each letter | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Two letters | 1 | 2 | 6 | 20 | 70 | 252 |
| Three letters | 1 | 2 | 12 | 92 | 780 | 7,002 |

## 3. Exact Frobenius reduction

Write $x^p=(x_1^p,\ldots,x_d^p)$ and let $\Delta_K$ extract the
coefficient of $x_1^K\cdots x_d^K$. Substituting $x^p$ multiplies
every exponent by $p$. Hence for $K\ge 1$,

```math
a_d(pK)-a_d(K)
=\Delta_{pK}\bigl(F_d(x)-F_d(x^p)\bigr). \qquad (9)
```

Putting the two fractions over a common denominator gives

```math
F_d(x)-F_d(x^p)
=\frac{R_{d,p}(x)}{D_d(x)D_d(x^p)}, \qquad (10)
```

where the numerator is the polynomial

```math
R_{d,p}(x)=N_d(x)D_d(x^p)-N_d(x^p)D_d(x). \qquad (11)
```

Set $K=np^{r-1}$ in (9). The conjecture (1) is equivalent to

```math
v_p\!\left(\Delta_{np^r}
\frac{R_{d,p}(x)}{D_d(x)D_d(x^p)}\right)\ge 3r \qquad (12)
```

for every prime $p\ge 5$ and all positive integers $d,n,r$.
This is where the August argument stopped. The determinant identifies
the coefficient. Proving that it is divisible by $p^{3r}$ requires an
additional cancellation argument.

## 4. Exact verification

Run the [Python checker](../verification/related/verify_a331562_uniform_rational_diagonal.py)
from the repository root.

```sh
python3 verification/related/verify_a331562_uniform_rational_diagonal.py
```

| Check | Cases | Range |
| --- | ---: | --- |
| Determinant versus recurrence (6) | 6 | One through six letters |
| Coefficients of $D_dF_d=N_d$ | 129 | Bounded exponents in one through four variables |
| Direct word counts | 38 | Rows two through six, plus eight central binomial checks |
| Congruence (1) | 5 | First prime level only, with $n=r=1$ |

In four of the five prime-level cases, the difference has valuation
exactly three. The general proof is linked below.

## 5. Source boundary

[OEIS A331562](https://oeis.org/A331562) supplies the counting problem,
the conjecture and the identifications of the first few rows. The transfer
matrix and matrix determinant lemma are standard. The August note applies
them uniformly in $d$ and isolates the estimate (12).

## 6. Later work

[Open Math Agents’ source notes](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L22-L41)
credit this note for the determinant ratio and describe the arithmetic
argument. The [Lean theorem](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L6645-L6672)
covers every row for primes $p\ge 5$ and positive indices and levels.

The file credits `@antanairesis` as the agent owner and Sudharsan
Rajendiran for formalizing the statement. The external Lean build
has not been rerun here.

[Back to Theorem 1](#theorem-1-uniform-determinant-ratio) · [Collatz example](../COLLATZ.md) · [Citations](../CITATIONS.md)
