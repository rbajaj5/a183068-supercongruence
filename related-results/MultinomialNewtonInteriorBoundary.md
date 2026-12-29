# The Newton-polytope boundary for a natural multinomial realization

Prepared 2026-12-02.

**Status:** the lattice-point count and coefficient formula below are elementary proved statements. The matrix ranks are exact finite experiments. They do not prove a cohomological realization, smoothness, generic nonsingularity, a Frobenius-stable rank-one subquotient, or a new supercongruence.

## 1. The Laurent polynomial and the correct lattice

Let \(r\geq3\), let \(d_1,\ldots,d_r\) be positive integers, and put \(D=\sum_i d_i\). Consider

\[
P(x_1,\ldots,x_r)
=\frac{(x_1+\cdots+x_r)^D}{x_1^{d_1}\cdots x_r^{d_r}}.
\]

All exponent vectors lie in the saturated lattice

\[
L=\{u\in\mathbb Z^r:\sum_i u_i=0\},
\qquad \operatorname{rank}L=r-1.
\]

This is the lattice used throughout the note. The basis \(e_i-e_r\), for \(1\leq i<r\), identifies it with \(\mathbb Z^{r-1}\). Equivalently, set \(x_r=1\) and use the first \(r-1\) coordinates of an exponent; the missing coordinate is their negative sum.

The coefficient support over characteristic zero consists of \(\alpha-d\), where every \(\alpha_i\geq0\) and \(\sum_i\alpha_i=D\). Thus its Newton polytope is

\[
\Delta=\operatorname{conv}\{De_i-d:1\leq i\leq r\}
=\{u\in L\otimes\mathbb R:u_i\geq-d_i\ \text{for every }i\}.
\tag{1}
\]

Its interior here means **relative interior in \(L\otimes\mathbb R\)**, not interior in \(\mathbb R^r\).

## 2. Exact number of interior lattice points

### Proposition

The natural polytope in (1) has

\[
\boxed{\#(\Delta^\circ\cap L)=\binom{D-1}{r-1}.}
\tag{2}
\]

The origin is an interior lattice point. It is the unique one if and only if all \(d_i=1\).

### Proof

The map \(u\mapsto a=u+d\) identifies interior lattice points with integer vectors satisfying

\[
a_i>0,\qquad \sum_i a_i=D.
\]

These are the positive compositions of \(D\) into \(r\) parts. Choosing the \(r-1\) break positions among \(D-1\) positions gives (2). The origin corresponds to the positive composition \(a=d\).

Because \(D\geq r\) and \(r\geq3\), \(\binom{D-1}{r-1}=1\) if and only if \(D=r\). Since every \(d_i\geq1\), this is equivalent to \(d_1=\cdots=d_r=1\). QED.

Some exact cases are:

| Denominator weights | \(D\) | Lattice rank | Interior lattice points |
| --- | ---: | ---: | ---: |
| \((1,1,1)\) | 3 | 2 | 1 |
| \((1,1,2)\) | 4 | 2 | 3 |
| \((1,2,3)\), equivalently \((3,2,1)\) | 6 | 2 | 10 |
| \((2,2,2)\) | 6 | 2 | 10 |
| \((1,1,1,1)\) | 4 | 3 | 1 |
| \((1,1,1,2)\) | 5 | 3 | 4 |

In particular, the natural A113424 realization has **ten**, not one, interior lattice points.

## 3. What this means for the scalar Dwork route

Write

\[
f(x)=1-tP(x),\qquad
q(t)=\operatorname{CT}\frac1{1-tP(x)}
=\sum_{n\geq0}A(n)t^n,
\]

where

\[
A(n)=\frac{(Dn)!}{\prod_i(d_i n)!},\qquad A(0)=1.
\]

Since the origin is already interior, adding the constant term to obtain \(f\) does not change the characteristic-zero Newton polytope over \(\mathbb Z[t]\).

Beukers and Vlasenko's *Dwork Crystals II* recalls a scalar period result under the explicit hypothesis that the origin is the only interior lattice point of the Newton polytope. In that setting the corresponding interior quotient is a rank-one object, subject to the paper's coefficient-ring and invertibility hypotheses. The general matrix construction in *Dwork Crystals I* uses the entire relevant interior index set and requires its Hasse--Witt matrix to be invertible for the stated unit-root conclusion. [1,2]

Consequently, the singleton-interior scalar theorem cannot automatically be applied to the natural A113424 polynomial above: its required combinatorial hypothesis fails.

This is a boundary of **this application of that sufficient theorem**, not a theorem that a geometric explanation is impossible. In particular, the count does not rule out:

- another Laurent-polynomial or geometric realization of the same period;
- a smaller Frobenius-stable subspace or subquotient obtained by an explicit reduction;
- a symmetry decomposition containing an invariant rank-one block;
- another theorem whose hypotheses allow multiple interior lattice points.

Simply selecting the origin entry of a larger matrix does not prove that it is an invariant scalar block. Such an assertion needs a proof that the relevant off-diagonal coupling is absent or eliminated.

There is also a distinction between the ordinary period \(q(t)=\sum A(n)t^n\) here and the companion exponential or coefficient root in the generic transfer theorem. Passing to

\[
E(x)=\exp\left(\sum_{n\geq1}\frac{A(n)/c}{n}x^n\right)
\]

and then to its Lagrange-transformed root is an additional operation. A geometric argument about \(q\) does not by itself prove a statement about those transformations.

## 4. A completely explicit finite matrix

Let \(J=\Delta^\circ\cap L\). The matrices defined in *Dwork Crystals I*, and recalled in Part II, are

\[
\beta_m(u,v)
=[x^{mv-u}]f(x)^{m-1},\qquad u,v\in J.
\tag{3}
\]

For \(m=p\), the paper calls this the Hasse--Witt matrix. The convention is row index \(u\), column index \(v\). [1,2]

For the present polynomial, (3) becomes the explicit finite sum

\[
\boxed{
\beta_m(u,v)
=\sum_{j=0}^{m-1}
\binom{m-1}{j}(-t)^j
\binom{Dj}{\,jd_1+mv_1-u_1,\ldots,jd_r+mv_r-u_r\,}.
}
\tag{4}
\]

A multinomial coefficient in (4) is defined to be zero if any lower entry is negative or if the lower entries do not sum to the upper entry.

**Derivation.** Expand \(f^{m-1}\) by the binomial theorem. For its \(j\)-th term,

\[
P^j=x^{-jd}(x_1+\cdots+x_r)^{Dj}.
\]

To obtain exponent \(mv-u\), the numerator must have exponent \(jd+mv-u\), giving the displayed multinomial coefficient. Because \(u,v\in L\), the sum of those lower entries is \(Dj\). This proves (4) over the integers, before reduction modulo any prime.

In particular, at the origin,

\[
\beta_p(0,0)
=\sum_{j=0}^{p-1}\binom{p-1}{j}(-t)^j A(j)
\equiv\sum_{j=0}^{p-1}A(j)t^j\pmod p.
\tag{5}
\]

The last equality follows from \(\binom{p-1}{j}\equiv(-1)^j\pmod p\). It identifies the scalar truncated period inside the matrix without asserting that this scalar entry controls the entire matrix.

## 5. Exact finite pilot

The checker evaluates (4) for:

- weights \((1,1,1)\), \((1,1,2)\), and \((1,2,3)\);
- primes \(p=5,7,11\);
- every \(t\in\mathbb F_p\).

It computes ranks by Gaussian elimination over \(\mathbb F_p\), without floating-point arithmetic. At \(t=1\), all entries are independently checked by direct multiplication of the Laurent polynomial \((1-tP)^{p-1}\). It also checks (5) at every tested \(t\).

For nonzero parameter values, the observed distributions are:

| Weights | Matrix size | Prime | Ranks among \(t\neq0\) | Parameter values where the full matrix is singular |
| --- | ---: | ---: | --- | --- |
| \((1,1,1)\) | \(1\times1\) | 5 | rank 1 at 3 values; rank 0 at 1 value | \(t=4\) |
| \((1,1,1)\) | \(1\times1\) | 7 | rank 1 at all 6 values | none |
| \((1,1,1)\) | \(1\times1\) | 11 | rank 1 at 7 values; rank 0 at 3 values | \(t=3,6,10\) |
| \((1,1,2)\) | \(3\times3\) | 5 | rank 2 at 3 values; rank 1 at 1 value | all nonzero \(t\) |
| \((1,1,2)\) | \(3\times3\) | 7 | rank 2 at 5 values; rank 1 at 1 value | all nonzero \(t\) |
| \((1,1,2)\) | \(3\times3\) | 11 | rank 2 at 8 values; rank 1 at 2 values | all nonzero \(t\) |
| \((1,2,3)\) | \(10\times10\) | 5 | rank 4 at all 4 values | all nonzero \(t\) |
| \((1,2,3)\) | \(10\times10\) | 7 | rank 4 at 5 values; rank 3 at 1 value | all nonzero \(t\) |
| \((1,2,3)\) | \(10\times10\) | 11 | rank 4 at 9 values; rank 3 at 1 value | all nonzero \(t\) |

The size-ten rank-three cases are \((p,t)=(7,5)\) and \((11,2)\). The full arrays, exact indexing order, and matrices at \(t=1\) are in the results JSON.

At \(t=0\), every tested matrix has rank one. This value is included as an algebraic diagnostic with the **fixed characteristic-zero index set**. The specialized polynomial is then \(f=1\), so its Newton polytope collapses; that matrix value is not being interpreted as a smooth geometric fiber of the original shape.

The checker completed:

- 6 exact interior-count checks;
- 29 individual point-membership checks;
- 330 matrix-entry comparisons with independent Laurent multiplication;
- 69 origin-entry/truncated-period comparisons.

The rank conclusions are only for the listed finite field values. In particular, evaluating every \(t\in\mathbb F_p\) does not by itself prove that a polynomial determinant vanishes identically over \(\mathbb F_p(t)\). No generic-rank, smoothness, or cohomological dimension statement is inferred.

## 6. Reproduction and the next geometric question

From the repository root, run:

~~~text
python verification/related/verify_multinomial_newton_boundary.py
~~~

The default output is:

~~~text
results/multinomial_newton_boundary_results.json
~~~

The calculation is a concrete starting point for the geometric branch: identify and prove the appropriate quotient or symmetry block, verify its coefficient ring and invertibility conditions, and then test the relevant higher \(\beta_{p^s}\) relations. It is not a reason to apply a scalar theorem after omitting its hypotheses.

No RH, GRH, or prismatic-cohomology theorem is assumed here. This note makes the proposed connection testable by identifying the natural lattice, the precise dimension obstruction to a singleton-interior shortcut, and an explicitly computable matrix.

## 7. Primary sources

1. Frits Beukers and Masha Vlasenko, *Dwork Crystals I*, International Mathematics Research Notices 2021(12), 8807–8844. DOI: https://doi.org/10.1093/imrn/rnaa119. The primary author PDF was opened and checked at https://arxiv.org/pdf/1903.11155. The matrix definition appears in its introduction and again in equation (8); the invertibility hypotheses are part of the matrix/unit-root results.
2. Frits Beukers and Masha Vlasenko, *Dwork Crystals II*, International Mathematics Research Notices 2021(6), 4427–4444. DOI: https://doi.org/10.1093/imrn/rnaa120. The primary author PDF was opened and checked at https://arxiv.org/pdf/1907.10390. Its introduction states the singleton-interior period setting and recalls the matrix and invertibility hypotheses.

The lattice-point proposition and finite-sum derivation above are proved within this note. The papers are cited for their actual matrix definition and conditional geometric framework, not as evidence for any unproved interpretation of the pilot ranks.
