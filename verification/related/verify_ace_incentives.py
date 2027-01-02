"""Ace points, two competing incentives, and the q=1 incidence count."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from math import comb

RANKS = "A 2 3 4 5 6 7 8 9 10 J Q K".split()
DECK = tuple(r+s for r in RANKS for s in "CDHS")
RANK = {card: 1+i//4 for i,card in enumerate(DECK)}


def score(card, rules):
    if RANK[card] == 1:
        return 1
    if rules == 30:
        return {"2S":1, "9S":9, "10D":12}.get(card,0)
    if rules != 100:
        raise ValueError("use 30 or 100")
    return RANK[card] if card.endswith("S") else 6 if card == "10D" else 0


@lru_cache(None)
def captures(ranks, bid):
    """Nonempty maximal disjoint takes on four physical positions."""
    sets = [u for u in range(1,16)
            if sum(ranks[i] for i in range(4) if u & (1 << i)) == bid]
    possible = {0}
    for u in sets:
        possible |= {v | u for v in possible if not v & u}
    return tuple(tuple(i for i in range(4) if v & (1 << i))
                 for v in sorted(possible) if v and all(u & v for u in sets))



HAND = ("9S", "10H", "JH", "JC")


@lru_cache(None)
def gaussian(n, k, q):
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return gaussian(n-1, k, q) + q**(n-k)*gaussian(n-1, k-1, q)


def incidence(n, a, k, q):
    return tuple(q**((a-j)*(k-j))*gaussian(a, j, q)*gaussian(n-a, k-j, q)
                 for j in range(min(a, k)+1))


def check_incidence():
    # Independent enumeration of rightmost pivot sets on a small flag.
    for n in range(1, 9):
        for k in range(n+1):
            for a in range(n+1):
                for q in (1, 2, 3, 5):
                    out = [0]*(min(a, k)+1)
                    for pivots in combinations(range(n), k):
                        j = sum(i < a for i in pivots)
                        out[j] += q**(sum(pivots)-k*(k-1)//2)
                    assert tuple(out) == incidence(n, a, k, q)
                    assert sum(out) == gaussian(n, k, q)
    for q in (1, 2, 3, 5, 7):
        assert sum(incidence(48, 4, 4, q)) == gaussian(48, 4, q)


def check_favours():
    # Only the first two turns of the 100-point game. Fixed reply with 5H.
    floor = ("AH", "4C", "5D", "6C")
    ranks = tuple(RANK[c] for c in floor)
    assert not set(floor).intersection(HAND) and "5H" not in floor+HAND
    payoffs = set()
    for ids in captures(ranks, 11):
        rest = [c for i,c in enumerate(floor) if i not in ids]
        assert sum(RANK[c] for c in rest) == RANK["5H"]
        first = score("JH", 100)+sum(score(floor[i], 100) for i in ids)
        second = 50+score("5H", 100)+sum(score(c, 100) for c in rest)
        payoffs.add((first, second))
    assert payoffs == {(1,50), (0,51)}
    for discount in (Q(1,3), Q(1,2), Q(2,3)):
        # A separate repeated game. Declining ends exchange, outside payoff 0.
        v_give = (2*discount-1)/(1-discount**2)
        v_receive = 2+discount*v_give
        assert v_give == -1+discount*v_receive
        assert (v_give >= 0) == (discount >= Q(1,2))
    return sorted(payoffs)


def check_fibres():
    # Off-center rank pairs embedded in the two phase preimages of an image.
    seen = 0
    for b in range(9, 14):
        for r in range(1, (b+1)//2):
            image = Q(2*r, b)
            for rank, x in ((r, image/2), (b-r, (1+image)/2)):
                assert x == (Q(rank,b) if 2*rank < b else Q(1,2)+Q(b-rank,b))
                assert 2*x-int(2*x > 1) == image
            seen += 1
    return seen


def enumerate_aces():
    deck = tuple(c for c in DECK if c not in HAND)
    all_floors = Counter()
    clear = {b: Counter() for b in (9,10,11)}
    gain = Counter()
    for floor in combinations(deck, 4):
        ranks = tuple(RANK[c] for c in floor)
        j = ranks.count(1)
        all_floors[j] += 1
        for b in clear:
            opts = captures(ranks, b)
            if not opts:
                continue
            if any(len(ids)==4 for ids in opts):
                clear[b][j] += 1
            # Reoptimize the capture when scoring aces as zero. The played
            # card and clear bonus cancel since a legal clear dominates.
            def best(value):
                return max(sum(value if ranks[i]==1 else score(floor[i],100)
                               for i in ids) for ids in opts)
            gain[b] += best(1)-best(0)
    rows = [all_floors, *clear.values()]
    return [tuple(row[j] for j in range(5)) for row in rows], dict(gain)


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    assert all(score(c, r)==1 for c in DECK if RANK[c]==1 for r in (30,100))
    check_incidence()
    print("Two-turn payoffs:", check_favours(), "off-center rank pairs:", check_fibres())
    rows, gain = enumerate_aces()
    assert rows == [(135751,52976,5676,176,1), (1312,1464,300,16,0),
                    (1787,1628,318,16,0), (2058,1708,342,16,0)]
    assert rows[0] == incidence(48, 4, 4, 1)
    assert gain == {9:22292, 10:20778, 11:21496}
    for name, row in zip(("all", "9", "10", "J"), rows):
        mean = Q(sum(j*n for j,n in enumerate(row)), sum(row))
        print(name, row, "mean floor aces", mean)
    print("Increment in total points at one per ace:", gain)
    assert sum(rows[0]) == comb(48,4)
    print("PASS  physical deals, incidence counts, score changes and incentives")


if __name__ == "__main__":
    main()
