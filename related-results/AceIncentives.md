# What is the incentive to leave an ace?

[Opening study](https://github.com/rbajaj5/sweep-ene) · [Marked A183068](MarkedA183068.md) · [Run the checks](../verification/related/verify_ace_incentives.py)

**Status.** Worked example and finite enumeration for the 100-point opening. The repeated-game incentive is an elementary deduction under the assumptions below. The field and phase comparisons are interpretations. No external theory is needed for the score calculation.

~~~sh
python3 verification/related/verify_ace_incentives.py
~~~

In both [Seep variants studied here](https://www.pagat.com/fishing/seep.html), **each ace scores one point**. A♠ scores once. Rank one determines which sets can be taken. One point determines the incentive to take them.

## Two plays and one point

Bid J and play J♥ on A♥, 4♣, 5♦, 6♣. Suppose the next player has 5♥ and uses it to clear. Both choices below take a maximal matching set. No other scoring card is involved.

| Your capture | Left for the five | Your points | Next player's points |
| --- | --- | ---: | ---: |
| A + 4 + 6 | 5 | 1 | 50 |
| 5 + 6 | A + 4 | 0 | 51 |

The second-turn sweep earns 50 in either case. **Leaving the ace transfers exactly one point.** Under the usual opposing-team scoring it changes the two-turn margin by two. With a fixed reply, these two scores provide no joint gain. A teammate's future opportunity, a different reply or a later contest can change the incentives.

## Can someone return the favor in another game?

Consider a separate, openly agreed repeated game. Each turn one player may pay a cost of one utility unit to give the other two. Turns alternate. A refusal ends the exchange and gives both zero thereafter. Both players value the next turn by a factor $\delta$ with $0\le\delta<1$.

The player asked to give now has continuation value

$$
V=-1+2\delta+\delta^2V=\frac{2\delta-1}{1-\delta^2}.
$$

The incentive to give is strict for $\delta>1/2$, weak at equality, and absent below it. The same test applies when roles switch. In a known last round, a player with no future benefit has no incentive to pay. If the benefit is just one throughout, the value becomes $-1/(1+\delta)$, always negative.

The benefit of two is an explicit utility assumption. The two-turn card example supplies a transfer of one. These are different models. This example assumes the exchange is permitted and visible to all participants. For a richer model of favor credits see [Olszewski and Safronov, *Efficient cooperation by exchanging favors*](https://api.repository.cam.ac.uk/server/api/core/bitstreams/0af48212-c837-4be3-ae02-0985dbddec89/content).

## Count aces before and after conditioning

Return to 9♠, 10♥, J♥, J♣ in the 100-point game. Let $J$ denote the number of aces among the four floor cards. Each column counts physical floors once.

| Event | 0 aces | 1 ace | 2 aces | 3 aces | 4 aces | Mean aces |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| All floors | 135,751 | 52,976 | 5,676 | 176 | 1 | 1/3 |
| Nine clears | 1,312 | 1,464 | 300 | 16 | 0 | 528/773 |
| Ten clears | 1,787 | 1,628 | 318 | 16 | 0 | 2312/3749 |
| Jack clears | 2,058 | 1,708 | 342 | 16 | 0 | 610/1031 |

The nine has the largest average ace haul **conditional on a sweep**. The jack sweeps most often. The jack collects 2,440 ace points on its 4,124 clearing floors, so its sweep contribution per deal is $2440/194580$.

To isolate the scoring incentive, hold all capture rules fixed, turn the ace score down to zero, then optimize each play again. Restoring the one-point rule adds **22,292**, **20,778** and **21,496** points respectively to the three bids across all 194,580 floors. These totals include partial captures.

## The field with one element comparison

Follow [Lorscheid, *Lectures on F1*, page 2](https://www.lorscheid.org/notes/Lectures_on_F1.pdf#page=2). Over a finite field of size $q$, distinguish a four-dimensional ace subspace $A$ inside a 48-dimensional space. Count four-dimensional subspaces $U$ with $\dim(U\cap A)=j$.

$$
N_j(q)=q^{(4-j)^2}
{4\brack j}_q {44\brack 4-j}_q.
$$

Choose the intersection inside $A$, choose the image of $U$ in the quotient, then choose the linear map from that image into $A/(U\cap A)$ specifying its lift after a splitting. The map has $(4-j)^2$ entries. The brackets are Gaussian binomial coefficients. At $q=1$ their polynomial values count subsets, giving $\binom4j\binom{44}{4-j}$, the first row above.

This is the $\mathbb F_1$ analogy. We specialize a counting polynomial. We still add the four one-point scores in the integers. The other three rows also depend on rank sums and disjointness. A dimension alone cannot recover them.

[Carl Lian's paper on prescribed incidence conditions](https://arxiv.org/abs/2308.00046) concerns maps from curves into projective space. It gives context for incidence questions. The finite subspace count above follows directly from the three choices and needs no theorem about curves.

## What Smithian Fold Theory contributes

Maria Smith and Ernos Labs give the two preimages of a phase $y$ in [FoldDynamics.lean, lines 15–23](https://github.com/MettaMazza/SFT-v4-LEAN-VERIFIED/blob/cf433237be2c21d681afc6e3966a42cd39cbf9aa/model/SFT/Foundation/FoldDynamics.lean#L15-L23). The theorem [exactTwoPreimages](https://github.com/MettaMazza/SFT-v4-LEAN-VERIFIED/blob/cf433237be2c21d681afc6e3966a42cd39cbf9aa/model/SFT/Foundation/FoldFibres.lean#L86-L93) characterizes their fibre. On the interval $(0,1]$ the two inputs are $y/2$ and $(1+y)/2$.

Here is our encoding of the [rank fold](https://github.com/rbajaj5/sweep-ene/blob/8b7a7b95e18cb2363da1fb189efd61e0f3c0cf66/FOLDS.md). For $1\le r<b/2$ set $y=2r/b$. Send rank $r$ to $r/b$ and the complementary rank $b-r$ to $1/2+r/b$. Both phases fold to $y$. At bid 11 the ace and ten therefore become $1/11$ and $13/22$, both mapping to $2/11$. This encoding works for all 24 off-center rank pairs across bids 9 to 13.

**Where it stops.** At the center of an even bid there is one rank. The game requires two distinct physical cards of that same rank. A two-preimage identity alone cannot supply the suit count $\binom{m_{b/2}}2$. We checked this comparison in rational arithmetic and did not rerun the external Lean build.

## Verification scope

The [independent checker](../verification/related/verify_ace_incentives.py) uses disjoint bit masks for captures. It checks all 194,580 floors on the stated hand, all 24 off-center pairs, and both legal branches of the two-turn example. It compares the incidence formula with every pivot set in dimensions 1 through 8 for $q=1,2,3,5$, then checks the total in dimension 48 also at $q=7$. The incentive boundary is evaluated at discounts $1/3,1/2,2/3$.
