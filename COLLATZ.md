# From a word count to rational Collatz cycles

[Supercongruences](README.md) / [August determinant method](related-results/A331562UniformRationalDiagonal.md) / [Plasma AI PR #61](https://github.com/plasma-ai/collatz/pull/61)

Plasma AI builds large families of rational cycles from short binary words.
The construction guarantees a common factor in the numerator and
denominator of every cycle. **How often does another factor cancel?**

For the example in [L14497, Section 5](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof.md#5-integer-checks),
exactly **24 of 3,024** rotation classes cancel an extra factor of five.
Here is how the word-counting method gives that number.

## One calculation

Take $(a,b,m,\ell)=(3,5,11,9)$ in Plasma AI’s construction.
Each of five slots receives a different nine-bit word with a single zero.
There are nine choices for the first slot, then eight, seven, six and five.
The construction identifies the five cyclic shifts of a tuple. This leaves
$9\cdot8\cdot7\cdot6\cdot5/5=3024$ classes.

The numerator $N$ of a word starts at zero. A new bit updates it by

```math
N(z0)=N(z),\qquad N(z1)=3N(z)+2^{|z|},
```

where $|z|$ is the number of bits already read.
Number the positions from zero. If the zero is at position $i$, the
word numerator satisfies $N(V)\equiv(-1)^i-1\pmod5$.

| Position of the zero | Possible words | Numerator modulo 5 |
| --- | ---: | ---: |
| Even | 5 | 0 |
| Odd | 4 | 3 |

To build the full word $w$, repeat the five chosen words $V_0,\ldots,V_4$
three times. Prefix each word in turn with the repeating pattern
`10`, `01`, `01`. This gives fifteen blocks of eleven bits.

The cycle starts at $N(w)/D$ with $D=2^{165}-3^{135}$. Let $M$ be
the common divisor guaranteed by the construction. The largest possible
denominator after removing $M$ is $R=|D|/M$. Here $5$ divides $R$, and
[Equation (3) of L14497](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof.md#2-a-common-divisor)
simplifies to

```math
\frac{N(w)}M\equiv3\sum_{i=0}^4N(V_i)\pmod 5.
```

So another five cancels exactly when the five residues sum to zero modulo five.
That requires zero or five odd positions. Only four distinct words
have an odd position, so the five even positions must all be used.
Their $5!$ orders give $5!/5=24$ classes.

## Check every class

The [Python checker](verification/related/verify_collatz_example.py) computes
the residue counts by counting paths. It then builds one full 165-bit word
per class and checks the test against the actual greatest common divisor.
Run it from the repository root with Python 3.10 or later.

```sh
python3 verification/related/verify_collatz_example.py
```

| What cancels beyond $M$? | Classes |
| --- | ---: |
| Nothing, so the reduced denominator is $R=\lvert D\rvert/M$ | 2,969 |
| A factor divisible by five | 24 |
| A factor greater than one and coprime to five | 31 |
| **Total** | **3,024** |

The single-prime test counts the 24 classes in the second row.
The full gcd tells us whether the reduced denominator $q$ equals $R$.

## Where the August method enters

[Ravi Bajaj](https://github.com/rbajaj5) and [Alexander “Ben” Burns](https://github.com/fqlx)
began the supercongruence project with a [joint proof for A183068](PROOF.md).
The link to Collatz came later, through a different sequence.

The [August 12 note on A331562](https://github.com/rbajaj5/a183068-supercongruence/blob/743fd95a72a5d254883cf7a1ad9436e93f102876/related-results/A331562UniformRationalDiagonal.md#L46-L98)
counts words by weighting the transitions of a finite graph. The matrix
determinant lemma turns those counts into coefficients of a rational
function. The same calculation works if the states record residues.

For a modulus $d$ coprime to six, start at zero. After reading a prefix
$z$, the state is $2^{-|z|}N(z)\bmod d$. Reading the next bit updates it
as follows.

| Bit | Next state | Weight |
| --- | --- | --- |
| 0 | $t/2$ | $x$ |
| 1 | $(3t+1)/2$ | $y$ |

Let $W$ be the resulting matrix with rows indexed by the old state.
When both bits lead to the same state, add their weights.
Let $e_i$ be the coordinate column at state $i$. For length $s$ and
$j$ ones, the number of words with numerator $h\bmod d$ is

```math
[x^{s-j}y^j]\left(
\frac{\det(I-W+e_{2^{-s}h}e_0^{\mathsf T})}{\det(I-W)}-1\right).
```

The ratio minus one is the entry of $(I-W)^{-1}$ for paths from zero
to $2^{-s}h$. For $s=9$, $j=8$ and $d=5$ the five coefficients are
$(5,0,0,4,0)$, exactly the table above. For longer words the matrix lets
us compute the residue counts without listing every word.

## What the proposed refinement adds

[Plasma AI’s construction](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/models_computation/tao_power_rate/L14497_zero_classes_for_cycle_divisors/_proof.md#3-the-cut-the-count-and-the-reduced-denominator)
gives a reduced denominator $q$ dividing a specified $R$.
[The research note in PR #61](https://github.com/rbajaj5/collatz/blob/3189e3ea55f52813ffe208ef74380d1a72f36a12/wiki/research/models_computation/tao_power_rate/exact_cycle_denominators.md)
proposes that exponentially many classes have $q=R$ throughout the same
exponent range. It also estimates the distribution of the extra factors.

The asymptotic proof fixes all but one block and adapts
[C. M. Hong’s counting argument](https://hexagonmath.org/pdf/2612.04976v1)
using [L14507, Lemma 2](https://github.com/plasma-ai/collatz/blob/e501190a82635e166e47e06e713026508bd8f32d/wiki/theory/g0_cycles/L14507_rational_cycles_with_a_prescribed_numerator/_proof.md#L245-L293).
The August determinant method supplies the separate finite calculation.
These cycles are negative. The proposed result leaves the positive integer
Collatz conjecture open.

## Further reading

- [Open Math Agents’ A331562 proof](https://github.com/lefttosolve2/open-math-agents/blob/919f7e31225cbaaf1cb8e26656c2b0aaf009236e/proofs/oeis-a331562.lean#L22-L41) credits the determinant ratio and develops the arithmetic needed for the original sequence.
- [Supercongruences in rational Collatz dynamics](https://github.com/rbajaj5/supercongruences-in-rational-collatz-dynamics) studies how counts change across prime-power levels.
