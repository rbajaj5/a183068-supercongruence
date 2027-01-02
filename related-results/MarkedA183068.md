# A183068 with marked positions

[Core proof](../PROOF.md) · [Exact verifier](../verification/related/verify_marked_a183068.py) · [Ace incentives](AceIncentives.md) · [Claim ledger](../RESULT_INDEX.md#core-result)

**What changes when the word remembers which positions we selected?** At every prime $p$ and level $r\ge1$, the original modulus $p^{2r}$ survives coefficient by coefficient if a marker $x$ is replaced by $(1+x)^p-1$. Simply using $x^p$ can lose a power of $p$. After normalizing a fixed summand, the number of represented colors controls a different valuation.

**Status.** The marked identity is a deduction from the [Bajaj–Burns proof](../PROOF.md) of Peter Bala's conjecture for Paul D. Hanna's [A183068](https://oeis.org/A183068). The normalized formulas below are a complete unchecked draft using elementary binomial identities. The game is a worked example. Independent mathematical review and a priority check remain open. No originality claim is intended.

Run from the repository root with Python 3.10 or later.

~~~sh
python3 verification/related/verify_marked_a183068.py
python3 verification/related/verify_ace_incentives.py
~~~

**Four aces and 44 other cards occur inside a single summand.** The word model below recovers the exact ace distribution on an opening floor. It also gives two different limits for the same distribution when we replicate the deck.

## 1. Mark four positions

Write the summands as words in six letters with multiplicities $k,k,k,k,n-k,n-k$.

$$
F(n,k)=\frac{(2n+2k)!}{k!^4(n-k)!^2}.
$$

Treat the first four letters as ace suits. Color the other positions in two background classes. At $(n,k)=(23,1)$ each word has one ace of each suit and 22 positions of each background color. This matches the unseen deck after a four-card hand without aces. The background split is arbitrary. It preserves the ace count and loses the ranks needed to decide a sweep.

Mark an ace position by $x$, another position by $y$, and record the summand by $z$.

$$
G_n(x,y,z)=\sum_{k=0}^n F(n,k)z^k(1+x)^{4k}(1+y)^{2(n-k)}.
$$

Setting $(x,y,z)=(0,0,1)$ returns A183068. At $n=23$ the coefficient of $x^jy^{4-j}z$ divided by $F(23,1)$ counts floors with $j$ aces. Across $j=0,\ldots,4$ this gives **135751, 52976, 5676, 176, 1**. Their sum is 194,580. The score polynomial $H(u)=\sum_j\binom4j\binom{44}{4-j}u^j$ satisfies $H'(1)/H(1)=1/3$, the expected ace points present before the reveal.

## 2. A marked corollary and a failed shortcut

**Corollary of the termwise proof.** For every prime $p$ and $n,r\ge1$, set $N=np^r$ and $\phi_p(x)=(1+x)^p-1$. Coefficientwise over the integers,

$$
G_N(x,y,z)\equiv G_{N/p}(\phi_p(x),\phi_p(y),z^p)\pmod{p^{2r}}.
$$

**Proof.** For $p\nmid k$, Lemma 1 of [the core proof](../PROOF.md) makes the entire summand vanish. For $k=p\ell$, Lemma 3 replaces $F(N,p\ell)$ by $F(N/p,\ell)$ at the stated precision. The remaining factors agree exactly because $1+\phi_p(x)=(1+x)^p$ and the background exponent also scales by $p$. The same reasoning keeps four separate suit variables. This uses the supplied all-prime argument, including its binary case.

**The binary case.** Normalize $v_2(2)=1$. The substitution is exactly $2x+x^2$, preserving the mixed choices. In Lemma 2 the only possible negative scaling sign has $s=0$ and is invisible modulo two. At $r=1$ every odd-index coefficient already vanishes modulo four by Lemma 1. For the even index $2\ell$, the smaller multinomial has a repeated positive part $b$ and hence an even factor $\binom{2b}b$. This supplies the second power left open by the quotient estimate. For $r\ge2$ Lemma 3 supplies the full modulus. The markers require no division. At $n=1$, the indices $0,1,2$ have weights $6,720,2520$ at level one and $2,0,24$ on the lifted side, pairwise equal modulo four.

**A counterexample one power short.** The substitution $x\mapsto x^3$ drops the term where exactly one ace is marked. At $N=9$, $p=3$, $r=2$, the coefficient of $xy^3z^3$ is

$$
F(9,3)\cdot12\binom{12}{3}\equiv27\pmod{81}.
$$

The shortcut gives zero. For the actual deck slice, $v_3(F(23,1))=v_3(F(69,3))=4$ and the difference has valuation 6 by direct calculation. Divide **these two scalar weights** by 81. For the same monomial the correctly lifted and tripled sides then both give $3\bmod 9$, while cubing $x$ still gives zero. Dividing a general congruence by 81 would require four additional powers of precision.

## 3. An exact law for the normalized counts

This part is an independent calculation. Take $at$ marked cards and $bt$ ordinary cards. Draw $m$ without replacement. The fraction of hands with exactly $j$ marked cards is

$$
P_j(t)=\frac{\binom{at}j\binom{bt}{m-j}}{\binom{(a+b)t}m}.
$$

For our deck $(a,b,m)=(4,44,4)$. This is the normalized slice $n=23t$, $k=t$. Replication makes a mathematical deck with multiple copies of each card.

**Proposition.** For any positive integers $a,b$, integer $m\ge2$, prime $p$ and $t=p^r\ge m$, every interior count satisfies

$$
v_p(P_j(t))=r+v_p\left(\frac{abm}{(a+b)j(m-j)}\right),\qquad 0<j<m.
$$

**Proof.** For $1\le d\le t$ and $c>0$ integral, use

$$
\binom{ct}d=\frac{ct}{d}\prod_{i=1}^{d-1}\frac{ct-i}{i}.
$$

Every factor in the product is a unit at $p$ since $i<p^r$ gives $v_p(i)<r$. Apply the identity to all three binomial coefficients. This proves the formula without assumptions on divisibility of $a,b$ or $a+b$.

As $r$ grows, the ordinary real limit is the binomial law with success probability $a/(a+b)$, by taking leading coefficients. In the $p$-adics all interior entries tend to zero. The endpoint ratios tend to $b/(a+b)$ and $a/(a+b)$ by cancelling $t$ in their product formulas. The mean is always $ma/(a+b)$. For Sweep the real limit has success probability $1/12$, while the 3-adic limit is $(11/12,0,0,0,1/12)$. These are limits of rational weights in different topologies.

**Sharp error for Sweep.** For every $r\ge1$ the five valuations of the errors relative to that 3-adic limit are

$$
(r-2,\ r-2,\ r-1,\ r-2,\ r-2).
$$

For $r\ge2$ the interior entries follow from the proposition. At $r=1$ its product proof still works for these three numerators, and the denominator uses $48t-3$ of valuation one, equal to $v_3(3)$. For either endpoint put $c=4$ or $44$ and $f(X)=(X-1)(X-2)(X-3)$. Its error is

$$
\frac{c}{48}\frac{f(ct)-f(48t)}{f(48t)}.
$$

The prefactor has valuation $-1$ and the denominator has valuation one. The numerator is $(c-48)t$ times a factor congruent to $11\bmod 3$, giving valuation $r$. This proves the endpoint claims as well.

## 4. Keep all six colors

Let the positive color sizes be $c_1,\ldots,c_h$ with sum $C$. A sample profile $d_i\ge0$ has total $m\ge1$, support $I=\{i:d_i>0\}$ and $s$ occupied colors. For any prime $p$ and $t=p^r\ge m$ the exact formula is

$$
v_p\left(\frac{\prod_i\binom{c_i t}{d_i}}{\binom{Ct}{m}}\right)
=(s-1)r+v_p\left(\frac mC\prod_{i\in I}\frac{c_i}{d_i}\right).
$$

Apply the product calculation in Section 3 to each occupied color once and subtract the denominator valuation. No valuation is taken at $d_i=0$. This includes $p=2$ since $v_2(c_i2^r-j)=v_2(j)$ whenever $0<j<2^r$. There is no sign ambiguity in a valuation. At the boundary $m=t=2$, two different singleton colors of initial size one give probability $4/6$ with valuation one, exactly as predicted.

The size condition matters. For $p=t=2$, sizes $(1,2)$ and sample $(1,2)$ of total three, the probability is $3/5$ of valuation zero. Substitution in the formula would give one. Even positive probabilities can violate the extrapolation.

For the A183068 slice take $(1,1,1,1,22,22)$. A sample containing all four aces occupies four colors, giving slope three. If we only keep the total ace count, drawing four **ace-type cards** allows repeated suits in the replicated model. That event occupies one merged color and has slope zero. At $t=1$ the events coincide. This explains why forgetting the suit labels before replication changes the question.

## 5. The same floor count starts a different tower

MacMahon's box count $B(1,4,44)=\binom{48}4$ counts the same floor choices. Write $B_r=B(3^r,4\cdot3^r,44\cdot3^r)$. Tripling **all** dimensions differs from replicating cards while drawing four. In the [rectangular-box draft](RectangularBoxesAt3.md), the factor $D=1\cdot4\cdot44\cdot49$ is a 3-adic unit, while $v_3(B_0)=2$. The draft therefore gives

$$
v_3(B_r/B_{r-1}^3-1)=4r,\qquad
v_3(B_r-B_{r-1}^3)=4r+2\cdot3^r.
$$

Exact computations for levels 1 through 4 give **4, 8, 12, 16** for the quotient errors and **10, 26, 66, 178** for the differences. The source describes its result as a draft awaiting independent review.

## 6. Why 24 also appears in the Collatz calculation

In the [rational Collatz example](../COLLATZ.md), the 24 extra cancellations use the five even positions. Rotate each successful circle to put 0 first and read 2, 4, 6, 8 as ♣, ♦, ♥, ♠. This is a bijection to the $F(1,1)=4!$ orders of four labeled aces. The assignment of suits is arbitrary. The extra factor of five follows from the word arithmetic. The verifier reconstructs the gcd for all 3,024 circles before testing the bijection.

## Scope of the checks

The [verifier](../verification/related/verify_marked_a183068.py) uses integer arithmetic and rational fractions.

- For $1\le n\le5$, primes $2,3,5,7,11$ and levels from 1 through $4,3,2,2,1$ respectively, compare every summand and every marked coefficient of total degree four. This gives 12,750 coefficient comparisons.
- Test 8,060 interior valuations on the same primes for $1\le r\le6$, $2\le m\le\min(12,p^r)$ and $(a,b)$ equal to $(4,44),(1,2),(3,45),(6,9),(11,7)$. Test the five Sweep errors through level 40.
- Check every six-color profile with total $1\le m\le\min(6,p^r)$ for the same primes at levels 1 through 4. Check both the failed marker substitution and the out-of-range positive probability.
- Compute the first four rectangular triplings and all 3,024 rotation classes directly.

For related checks see the [core recurrence](../verification/verify_a183068.py), [box verifier](../verification/related/verify_rectangular_boxes_at_3.py) and [original cycle verifier](../verification/related/verify_collatz_example.py).
