# Eñe products and three meanings of shtuka

[Home](../README.md) · [Complete research map](MAP.md) · [Proof status](../RESULT_INDEX.md#eñe-products-and-shtukas) · [Reproduce](#reproduce)

**Which part of a supercongruence can a graph or a determinant see?** For A183068, one coefficient of the displacement logarithm recovers each adjacent difference. The generic intersection lengths forget how divisible it is. A determinant from a shtuka fiber explains an eñe multiplication law, but a single finite matrix cannot produce the whole sequence.

## Try the first two terms

The first positive-index counts are $26$ and $3246$. Encode the counts as ghosts, the coefficients of $-TH'/H$. The resulting series starts with $1-26T-1285T^2$. Multiplying by $(1-T)^{-25}$ makes the linear coefficient $-1$ without changing any adjacent difference. Write the result as $H^\circ$.

```math
H^\circ=1-T-1610T^2+\cdots,\qquad
[T^2]\frac12\log\frac{H^\circ(T^2)}{H^\circ(T)^2}
=\frac{3246-26}{2}=1610.
```

One factor of two comes from the denominator we cleared to recover the difference. The **other** is visible in $1610$. Replacing $H^\circ$ by $(1-T)(1-T^2)$ changes that coefficient to $1$ while preserving the normalized incidence table. This is a small test of any proposed geometric proof.

## Follow the object through the calculation

| Starting object | What survives | What still needs proof |
| --- | --- | --- |
| [An integer sequence](ARITHMETIC.md#two-coordinate-systems) | Möbius inversion gives candidate primitive cycle counts. At prime powers these equal the local displacement coordinates. | Integrality, positivity and extra prime powers are separate questions. |
| [Le Blanc’s framed graph](ENE.md#where-eñe-enters-the-geometry) | Its special factors multiply according to the incidence table. The full equation retains higher coefficients. | The structure constants alone do not imply the extra factor in A183068. |
| [A Drinfeld shtuka on a curve](GEOMETRY.md#tensor-products-on-a-fiber) | Away from the legs, a full Frobenius return gives a linear map. Tensoring two such maps multiplies their determinant polynomials by eñe. | A fiber polynomial need not determine even the position of a leg. |
| [ULAM’s arithmetic structure](GEOMETRY.md#the-numerical-descent-test) | Its descent axiom tests dimensions after twisting every test matrix. | Two idempotents over the field of four elements have identical determinants and opposite descent behavior. |

The last three rows use distinct definitions. No equivalence of their categories is assumed. In particular the [source audit](https://github.com/rbajaj5/shtukas-existence-audit) concerns a separate existence argument. No downstream global conjecture is an input to the arithmetic here.

The two paths below arrive at the same multiplication rule. On the left the coefficients live in a torsion-free ring. On the right the tensor identity holds over the fiber field even when ghosts cannot distinguish series.

```mermaid
flowchart TD
  A["Integral graph labels"] --> B["Local factor expansions"]
  B --> C["Multiply using incidence lengths"]
  D["Two shtuka fibers"] --> E["Linear return maps"]
  E --> F["Determinant of the tensor return"]
  C --> G["Eñe product"]
  F --> G
  G --> H["Pointwise product of ghosts"]
```

The arithmetic descent test has its own input, a subspace with fixed ambient coordinates. The [two idempotents](GEOMETRY.md#the-numerical-descent-test) explain why there is no arrow back to that test from the polynomial alone.

## A choice of paths

- **Start from the proof.** Read [carries and scaling](../PROOF.md#the-proof-in-one-screen), then [the displacement formula](ENE.md#a-graph-that-records-the-difference). Replace a $p^{2r}$ statement by a $p^r$ condition on the local coordinates. The [cyclotomic coefficient argument](../related-results/CyclotomicRationalFramingTower.md) uses the opposite log sign.
- **Start from a counterexample.** Compare [two boxes](ARITHMETIC.md#an-exact-mixed-valuation-at-three). Both powered differences have order $4r+1$, yet the two eñe products give distinct leading orders at every level. A [positive cycle construction](ARITHMETIC.md#positive-cycle-models) explains what can still be realized.
- **Start from geometry.** Compare [a fiber calculation over five elements](GEOMETRY.md#tensor-products-on-a-fiber) with [the growth obstruction](GEOMETRY.md#why-a183068-has-no-fixed-trace-model). The formal equation for A183068 is transcendental in these coordinates. This leaves open what a varying family or an extraction from a larger object could explain.
- **Start from data.** In the [Gaussian-prime experiment](../experiments/gaussian-prime-gram-zooms/README.md), the order at $T=1$ gives zero-lag covariance up to scale. To get [all other lags](../experiments/gaussian-prime-gram-zooms/LAGS.md#the-identity), retain a second operator. For a split hit of norm 5 its first lag is negative. The [unit-root refinement](../experiments/gaussian-prime-gram-zooms/CM_REFINEMENT.md) concerns digits in a local field, a different use of the prime.
- **Start from entropy.** [Counting completions](GEOMETRY.md#an-entropy-identity) gives a local determinant evaluated at $p^{-1}$. The example with $(1,2)$ at $p=3$ separates a real entropy increment from a vanishing finite carry.

## Reproduce

From the repository root with Python 3.10 or newer and assertions enabled, run

```sh
python3 verification/run_comparison.py
```

This runs the integrity and coverage checks, the original arithmetic controls, the [new exact checker](../verification/verify_ene_shtukas.py), and the Gram factor tests using the standard library. Add `--tables` to check the saved numerical covariance tables with NumPy, SciPy and pandas. The tests read the stored observations. Rebuilding the clouds is [a separate experiment](../experiments/gaussian-prime-gram-zooms/LAGS.md#reproduction).

The new checker compares five calculations.

| Calculation | Finite range |
| --- | --- |
| Euler exponents, formal series division, normalized graph and cycle product | A183068 with each example box through degree 24 at $2,3,5,7$ |
| Framed factor multiplication | All ordered indices $1$ through $36$ at the same four primes, including the diagonal |
| Mixed leading digit | $1\le a\le b\le c\le10$ under the [unit and valuation hypotheses](ARITHMETIC.md#an-exact-mixed-valuation-at-three), $1\le r\le6$, using residues modulo $3^{60}$ |
| [Higher box comparisons](ARITHMETIC.md#reading-the-higher-box-comparisons) | The two cross series through degree 9, using levels 0 through 3 |
| Geometry and information | The rank-one example over five elements, all five lines over four elements, and the $1,536$ admissible binary matrix triples of size two |

For a new sequence, use [the exact series functions](../verification/ene.py). Lists start at index zero. Work in characteristic zero before reducing ghosts.

```python
from verification.ene import coordinates, from_ghosts, star, ghosts

h = from_ghosts([0, 26, 3246])
k = from_ghosts([0, 2, 20])
assert coordinates(h, 2)[2] == 1610
assert ghosts(star(h, k)) == [0, 52, 64920]
```

Finite checks can catch a sign error or disprove an implication. The all-level and transcendence claims have written arguments in [Arithmetic](ARITHMETIC.md) and [Geometry](GEOMETRY.md). They remain drafts for independent review.
