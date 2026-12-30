# Which ternary deletions preserve the extra power of 3?

**Of the 134,217,728 masks, exactly 351 work for every starting cube and every depth.** Keep the whole cube, or keep exactly three mutually incomparable blocks. In the latter case the congruence is an equality. In particular, every proper deletion keeping four or more blocks fails for some starting cube of side at most three.

> **Complete computer-assisted proof draft · December 30, 2026.** Two implementations check the finite exclusion. The positive cases have all-depth proofs below. External mathematical review and priority checks remain open. The narrower problem of iterating from **one fixed unit cell** has [two unresolved orbits](#starting-only-from-one-cell).

[Run both searches](../verification/related/verify_ternary_masks.py) · [Exact counts](../verification/related/ternary_masks.csv) · [Fourier search](../verification/related/ternary_masks.cpp) · [Independent audit](../verification/related/ternary_mask_audit.cpp)

## The model

A mask $D$ is any subset of $B=\{0,1,2\}^3$, **listing the retained positions**. Start with the full $n$-cube $X_0=[n]^3$, where $[n]=\{0,\ldots,n-1\}$. At each step put a copy of the preceding object in each retained position, without rotations.

```math
X_r(D,n)=\bigcup_{d\in D}\left(3^{r-1}n d+X_{r-1}(D,n)\right).
```

Use the induced coordinatewise order, so comparisons across holes still count. Write $I_r(D,n)$ for the number of order ideals, including the empty ideal. Equivalently, count antichains by taking the maximal elements of each ideal. The reverse map takes the down-closure **in the surviving poset**.

Let $P(n)$ be the solid cube count [A008793](https://oeis.org/A008793). MacMahon's formula gives $P(1)=2$, $P(2)=20$, $P(3)=980$. The question uses the quantifiers in [Enze Long's Theorem 2](https://github.com/lavidal/SolvedConjectures/blob/7a917ae17909588cffc5ceb531eeb1c167527ce0/papers/macmahon-a008793/paper.tex#L41-L59).

```math
I_r(D,n)\equiv I_{r-1}(D,n)^3\pmod{3^{4r+1}}
\qquad\text{for every }n,r\ge1. \tag{1}
```

The Menger sponge retains the 20 digits with at most one coordinate equal to 1. Its first count is 274, and $274-2^3=266$ fails even modulo 3. The full cube gives $980-2^3=4\cdot3^5$.

## A three-test classification

The following conditions are equivalent.

1. The mask satisfies (1).
2. At $r=1$, the mask satisfies (1) for the three seeds $n=1,2,3$.
3. Either $D=B$ or $D$ is a three-element antichain in $B$.

**Proof of sufficiency.** For $D=B$, use Long's theorem. For an incomparable pair of digits there is one coordinate strictly larger and another strictly smaller. The corresponding blocks are separated in both directions regardless of the lower digits or the seed size. If the three digits form an antichain, the three blocks are disjoint as posets, so the choices of ideals multiply. Thus

```math
I_r(D,n)=I_{r-1}(D,n)^3=P(n)^{3^r}.
```

For instance, the three axis digits $(1,0,0),(0,1,0),(0,0,1)$ work. These masks work for every rectangular seed by the same argument with coordinatewise block lengths. Using the [solid rectangular result](RectangularBoxesAt3.md) for the full mask gives the identical classification for all rectangular seeds, since cubes are among them.

**Proof of necessity.** Condition 1 implies condition 2 immediately. The exact finite computation below proves that condition 2 leaves precisely the family in condition 3. No extrapolation from the first few depths is needed.

| Tests passed at depth 1 | Labelled masks | Symmetry classes |
| --- | ---: | ---: |
| Side 1 | 148,202 | 12,542 |
| Sides 1 and 2 | 1,107 | 106 |
| Sides 1, 2 and 3 | 351 | 43 |
| Of the final set, three-element antichains | 350 | 42 |
| Of the final set, full cube | 1 | 1 |

The final check compares the two sets of mask IDs directly. The first two tests alone would give false positives. Mask 3927855 gives 251 and 8,827,801,181 for the first two tests but its side-3 defect is 197 modulo 243.

## What Fourier analysis contributes

[Viazovska's proof in dimension eight](https://arxiv.org/abs/1603.04246) uses the Cohn–Elkies bound and a specially constructed auxiliary function. We borrow the idea of a nonnegative Fourier transform and a prescribed zero set. The arguments here use finite groups. No Euclidean packing bound or modular-form identity is assumed to imply a congruence.

### Detecting the Menger holes

Center the digits at zero in $\mathbb F_3^3$. The sum $g$ of the three axis indicators has values 3 at the origin, 1 on the six nonzero axis points and 0 on the remaining 20 digits. Summing characters on each line gives the unnormalized transform

```math
\widehat g(\xi)=3(3-\operatorname{wt}(\xi))\ge0.
```

Two distinct members of an antichain differ in at least two coordinates. Thus $g$ vanishes on their difference. For any code $C$ of minimum Hamming distance two or more, Fourier inversion gives

```math
3|C|=\sum_{x,y\in C}g(x-y)
=\frac1{27}\sum_\xi \widehat g(\xi)|\widehat {1_C}(\xi)|^2
\ge\frac{9}{27}|C|^2.
```

The plane $x+y+z=0$ over the field attains the bound 9 for codes. This controls size. Counting order ideals requires further information.

In fact, ternary Fourier magnitudes alone **cannot** classify the masks. Translating the three axis digits of the working example by $(2,0,0)$ modulo 3 preserves all magnitudes. It gives $\{000,210,201\}$, with a least element below two incomparable elements. Its ideal count is 5, so it fails the first test. Modular translation can change the order.

### An exact Fourier test on deletion choices

Use the Boolean group of subsets of the 27 positions, with symmetric difference as addition. Write $H=B\setminus D$ for the holes and $\chi_T(H)=(-1)^{|T\cap H|}$. For an antichain $A$ of the full first cube, the indicator of survival is

```math
1_{A\cap H=\varnothing}
=\prod_{a\in A}\frac{1+\chi_{\{a\}}(H)}{2}
=2^{-|A|}\sum_{T\subseteq A}\chi_T(H).
```

Enumerating the 980 antichains gives maximum size 7. Summing the indicators yields an integer Walsh expansion with nonnegative coefficients.

```math
128 I_1(D,1)=\sum_T c(T)\chi_T(H),\qquad
c(T)=\sum_{A\supseteq T}2^{7-|A|}.
```

Here and below the sum over $A$ ranges over antichains. Exactly 980 coefficients are positive because subsets of antichains are antichains. Their sum is $128\cdot980=125440$. Subtract the formula from its value at $H=\varnothing$ to obtain the first exact filter.

```math
I_1(D,1)\equiv8\pmod{243}
\iff
\sum_{|T\cap H|\ {\rm odd}} c(T)\equiv0\pmod{64\cdot243}.
```

The [primary code](../verification/related/ternary_masks.cpp) evaluates this expansion for every mask by fixing 12 high deletion bits and applying the 15-bit Walsh–Hadamard transform to the remaining coefficients. Each butterfly replaces $(u,v)$ by $(u+v,u-v)$. No intermediate absolute value exceeds 125440. See [O'Donnell, chapter 1](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf) for the Boolean Fourier basis.

| First count | Labelled masks | Classes | Classes also passing side 2 |
| ---: | ---: | ---: | ---: |
| 8 | 13,448 | 1,201 | 63 |
| 251 | 130,990 | 11,014 | 38 |
| 494 | 3,607 | 312 | 4 |
| 737 | 156 | 14 | 0 |
| 980 | 1 | 1 | 1 |

### A positive Fourier certificate for a single mask

There is also an order-sensitive spectral way to recognize the final family. Embed the digits in $G=(\mathbb Z/5)^3$ so that all possible coordinate differences from $-2$ to 2 are distinct. Let $V=B\setminus\{0\}$ and define

```math
K=\sum_{v\in V}(\delta_0+\delta_v)*(\delta_0+\delta_{-v}),\qquad
\widehat K(\xi)=\sum_{v\in V}|1+e^{2\pi i \xi\cdot v/5}|^2\ge0.
```

Here $K(0)=52$. Off the diagonal the kernel is 1 on differences of comparable pairs and 0 otherwise. With unnormalized transforms,

```math
\frac1{125}\sum_{\xi\in G}\widehat K(\xi)|\widehat {1_D}(\xi)|^2-52|D|
=\#\{(x,y)\in D^2:x\ne y,\ x,y\text{ comparable}\}.
```

Thus for a proper mask the classification is equivalently $|D|=3$ and zero excess in this identity. Padding is essential to the stated difference test. This identity recognizes a candidate analytically. The exhaustive exclusion is what rules out all other cardinalities.

## How to audit the finite calculation

Encode a retained digit $(x,y,z)$ by bit $9x+3y+z$, least significant bit first. The full mask is 134217727. Canonical representatives minimize this integer over the six coordinate permutations and simultaneous reversal of all three coordinates. These operations give poset isomorphisms or dualities at every level. Complementing an ideal gives a filter, so duality preserves the count. Independent axis flips are excluded.

**Exact antichain sweep.** On a cube of side $N=3n$, scan retained cells in decreasing lexicographic $(z,x,y)$ order. Keep the planar down-closure of the projections of previously chosen cells. A new cell can be selected exactly when its projection lies outside that downset. Indeed, earlier cells have greater or equal $z$, and the tie order prevents any earlier distinct cell from being below the candidate. Skipping leaves the state unchanged. Selecting adds the entire southwest rectangle of the projection. These moves are safe in place because every source excludes the projection and every destination contains it.

Planar downsets correspond to $N$ weakly decreasing heights from 0 to $N$, giving $\binom{2N}{N}$ possible states. Even at $N=9$ this is only 48,620 states. Each partial antichain is itself a full-grid antichain. Every count is at most the solid $9$-cube count, 3,120,344,782,196,754,906,063,540,800, well within unsigned 128-bit arithmetic.

**Separate audit.** The [second program](../verification/related/ternary_mask_audit.cpp) starts from the indicator of each antichain and computes all first counts by subset sums, without Fourier coefficients. It independently generates the symmetry closure. For larger boxes it processes whole layers of ideals, reducing modulo $19683=3^9$ after each layer.

For a layer $T$, let $J$ be the full planar downset forced by higher layers and $F$ the new full downset. A transition is possible precisely when

```math
J\subseteq F,\qquad \max(F)\setminus T\subseteq J.
```

In that case the chosen layer is uniquely $F\cap T$. All missing maximal corners must already be forced, and every other maximal corner is supplied by the layer. This proves the criterion even with empty layers or holes.

First sum over $J\subseteq F$ by adding one maximal cell at a time in increasing coordinate order. Each inclusion has one such path. Then for each unavailable cell $p$ in **decreasing** order subtract the value at $F\setminus\{p\}$ when $p$ is maximal in $F$. This removes the terms missing a required corner. Newly exposed smaller corners have not yet been processed, so the subtraction imposes exactly the previous restrictions. All intermediate values are nonnegative sums of at most 48,620 old residues, below $2^{32}$. The audit checks against underflow.

### Reproduce from the repository root

Use Python 3.9+ and GCC with C++17 and unsigned 128-bit support. The audit uses a 256 MiB first-count table. The runner builds in a temporary directory, uses four OpenMP threads by default and needs no downloads. Append `--serial` to run without OpenMP.

```sh
python3 verification/related/verify_ternary_masks.py
```

The runner compares both implementations on every one of the 12,542 representatives and reconstructs the [170-row CSV](../verification/related/ternary_masks.csv). The CSV is the union of the two conventions' side-2 survivors. Columns `block2` and `block3` give depth-1 counts at seed sides 2 and 3, respectively. Blank side-3 entries mean that the side-2 test failed. To obtain every first-test representative, including failures at side 2, run the primary executable with `--all`.

```sh
g++ -std=c++17 -O3 verification/related/ternary_masks.cpp -o /tmp/ternary-masks
/tmp/ternary-masks --all > /tmp/ternary-all.csv
g++ -std=c++17 -O3 -fopenmp verification/related/ternary_mask_audit.cpp -o /tmp/ternary-audit
OMP_NUM_THREADS=4 /tmp/ternary-audit > /tmp/ternary-audit.csv
```

The audit CSV gives counts modulo 19683 with $-1$ for skipped tests. Its last column is the unit-seed depth-2 count. The two programs have distinct first and second counting algorithms. The cross-check tests reproducibility. Independent mathematical review remains open.

## Two changes of quantifier or construction

### Starting only from one cell

If only $n=1$ is required, the two-depth filter leaves 375 masks in 45 classes. The classified 351 work at every depth. The other 24 form two orbits of size 12, both with $I_1=251$ and $I_2\equiv251^3\equiv7802\pmod{19683}$.

| Representative | Retained | Exact unit-seed $I_2$ | Side-2 block $I_1$ | $(I_1-20^3)\bmod243$ for side 2 |
| ---: | ---: | ---: | ---: | ---: |
| 12052722 | 15 | 269,437,630,365,874,394 | 9,905,050,178 | 108 |
| 64449493 | 18 | 328,807,793,972,633,246 | 4,233,391,302 | 112 |

Both fail the universal requirement. **Their unit-seed behavior from depth 3 onward remains open here.** The side-2 block test changes the seed and cannot settle that question.

There is a stronger conclusion for symmetric masks. Exactly seven of the 375 are invariant under central reversal. They are the full cube and six antichains comprising the center and an opposite pair incomparable with it. Thus for centrally symmetric masks the first two unit-seed tests suffice.

**Consequence for Fourier zero sets.** A nonzero function on $\mathbb F_3^3$ with real nonnegative Fourier coefficients has positive value at zero and satisfies $f(-x)=\overline{f(x)}$. Its zero set is inversion invariant and omits the origin. No such exact zero set, even translated, can pass both unit-seed tests. To see this, a translate is symmetric around some $c$ and excludes $c$, so has even size. Only the 18-cell orbit remains possible. Inversion symmetry would force its vector sum to equal $18c=0$ in the field. Summing the digits of representative 64449493 gives $(0,1,2)$ modulo 3. Coordinate permutations and global reversal preserve nonvanishing. This rules it out.

### Refining each original cell separately

Alternatively set $Y_0=[n]^3$ and $Y_r=3Y_{r-1}+D$ using set addition. At the first step retain cells whose coordinates **modulo 3** give a digit in $D$. The block model instead tests the three integer quotients by $n$. These coincide at unit seed. For cell refinement, the same side-1 filter followed by sides 2 and 3 leaves 763 masks in 65 classes and then **only the full cube**. The two programs check this separately in the `cell2` and `cell3` columns. Long supplies sufficiency again.

## Review checklist

- Check that the desired quantifiers are all seed sides and all depths. Keep the unit-only question separate.
- Check the Walsh sign convention against the direct subset counts, and the symmetry quotient against labelled masks.
- Inspect the direction of corner subtraction in the layer audit and the in-place selection invariant in the antichain sweep.
- Check the surviving ID set against the independently generated list of three-element antichains plus the full cube.
- Check the choice of Fourier group in each argument and the padded difference identity. No novelty claim is made.
