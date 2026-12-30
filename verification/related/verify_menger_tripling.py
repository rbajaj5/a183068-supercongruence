#!/usr/bin/env python3
"""Exact checks for the Menger deletion of a MacMahon box.

Run with Python 3.10+ from the repository root. See related-results/MengerTripling.md.
The induced order compares surviving cells coordinatewise even across gaps.
The tests also cover partial deletions and two families of rectangular blocks.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import comb, prod

G = list(product((-1, 0, 1), repeat=3))


def require(condition):
    if not condition:
        raise AssertionError("Exact verification failed")


def weight(x):
    return sum(c % 3 != 0 for c in x)


def kernel(x):
    return (3, 1, 0, 0)[weight(x)]


def difference(x, y):
    return tuple(a - b for a, b in zip(x, y))


def fourier():
    # Compute the character sum as c0 + c1*w + c2*w^2, where w^2+w+1=0.
    for xi in G:
        c = [0, 0, 0]
        for x in G:
            phase = sum(a * b for a, b in zip(x, xi)) % 3
            c[phase] += kernel(x)
        require(c[1] == c[2])
        require(c[0] - c[1] == 3 * (3 - weight(xi)))
    code = [x for x in G if sum(x) % 3 == 0]
    require(len(code) == 9)
    require(all(kernel(difference(x, y)) == 0 for x, y in combinations(code, 2)))


def comparable(x, y):
    return (all(a <= b for a, b in zip(x, y)) or
            all(b <= a for a, b in zip(x, y)))


def antichains(cells):
    # Each nonempty antichain has a unique first element in the input order.
    yield ()
    for i, x in enumerate(cells):
        rest = [y for y in cells[i+1:] if not comparable(x, y)]
        for tail in antichains(rest):
            yield (x,) + tail


def first_level():
    """Check every deletion pattern directly and by exact intersection counts."""
    holes = [x for x in G if kernel(x)]
    require(len(holes) == 7)
    occupied, fixed = Counter(), Counter()
    for cells in antichains(G):
        require(all(kernel(difference(x, y)) == 0 for x, y in combinations(cells, 2)))
        mask = sum(1 << i for i, x in enumerate(holes) if x in cells)
        occupied[mask] += 1
        if all((b, c, a) in cells for a, b, c in cells):
            fixed[mask.bit_count()] += 1
    require(fixed == {0: 10, 1: 6, 3: 4})
    require(sum(occupied.values()) == macmahon(3, 3, 3) == 980)
    losses = (0, 110, 192, 254)
    hist = Counter()
    for mask in range(128):
        chosen = [sum(x) for i, x in enumerate(holes) if mask >> i & 1]
        pos, neg, center = map(chosen.count, (1, -1, 0))
        containing = sum(n for m, n in occupied.items() if m & mask == mask)
        if not mask:
            expected = 980
        elif center:
            expected = 0 if pos + neg else 198
        elif pos and neg:
            expected = 0
        else:
            expected = (0, 110, 28, 8)[pos + neg]
        require(containing == expected)
        left = sum(n for m, n in occupied.items() if not m & mask)
        require(left == 980 - 198 * center - losses[pos] - losses[neg])
        deleted = {x for i, x in enumerate(holes) if mask >> i & 1}

        def keep(x, y, z):
            return (x-1, y-1, z-1) not in deleted

        require(left == count_layers(3, 3, 3, keep))
        hist[v3(left - 8)] += 1
    require(hist == {0: 96, 1: 30, 2: 1, 5: 1})
    require(occupied[0] == 274)
    print("128 masks by valuation:", dict(sorted(hist.items())))


def macmahon(a, b, c):
    u = prod(i + j + c + 1 for i in range(a) for j in range(b))
    v = prod(i + j + 1 for i in range(a) for j in range(b))
    require(u % v == 0)
    return u // v


def sponge(x, y, z):
    while x or y or z:
        if (x % 3, y % 3, z % 3).count(1) >= 2:
            return False
        x, y, z = x // 3, y // 3, z // 3
    return True


def solid(x, y, z):
    return True


def first_block(a, b, c):
    return lambda x, y, z: (x // a, y // b, z // c).count(1) < 2


def count_sweep(a, b, c, keep):
    """Scan antichains in decreasing (z,x,y) order. A state is a bit
    mask for the planar downset of the selected projections. A candidate
    is comparable to a previous selection iff its planar bit is set.
    Each legal selection adds the southwest rectangle under its projection.
    """
    dp = {0: 1}
    rect = {(x, y): sum(1 << (u*b+v) for u in range(x+1) for v in range(y+1))
            for x in range(a) for y in range(b)}
    for z, x, y in product(range(c-1, -1, -1), range(a-1, -1, -1), range(b-1, -1, -1)):
        if not keep(x, y, z):
            continue
        bit, lower = 1 << (x*b+y), rect[x, y]
        nxt = dp.copy()  # Skip this cell.
        for state, ways in dp.items():
            if not state & bit:
                added = state | lower
                nxt[added] = nxt.get(added, 0) + ways
        dp = nxt
    return sum(dp.values())


def count_layers(a, b, c, keep):
    """Independent check with full planar ideals, represented by column heights.
    J is the down-closure forced by higher layers. A new full closure K must
    contain J. Every maximal corner of K absent from this layer must already
    be in J. These constraints suffice since the selected layer is K intersected
    with its surviving cells. Sum over J by a zeta transform, then exclude each
    missing mandatory corner by inclusion-exclusion.
    """
    states = [s[::-1] + (0,) for s in combinations_with_replacement(range(b+1), a)]
    index = {s: i for i, s in enumerate(states)}
    moves = [[] for _ in range(a*b)]
    corners = [[] for _ in states]
    for i, h in enumerate(states):
        for x in range(a):
            if h[x] > h[x+1]:
                y = h[x] - 1
                j = index[h[:x] + (y,) + h[x+1:]]
                moves[x*b+y].append((i, j))
                corners[i].append((x, y))
    dp = [1] + [0] * (len(states)-1)
    for z in reversed(range(c)):
        # Add cells in a linear extension. Every J subset K contributes once.
        for edges in moves:
            for i, j in edges:
                dp[i] += dp[j]
        sums = dp
        dp = sums.copy()
        absent = {(x, y) for x in range(a) for y in range(b) if not keep(x, y, z)}
        if not absent:
            continue
        for i, tips in enumerate(corners):
            terms = [(i, 1)]
            for x, y in tips:
                if (x, y) in absent:
                    terms += [(index[states[k][:x] + (y,) + states[k][x+1:]], -s)
                              for k, s in terms]
            dp[i] = sum(s * sums[k] for k, s in terms)
            require(dp[i] >= 0)
    return sum(dp)


def v3(n):
    if n == 0:
        raise ValueError("zero has no finite order")
    n, v = abs(n), 0
    while n % 3 == 0:
        n, v = n // 3, v + 1
    return v


def tested(dims, keep, expected, prior, valuation, label):
    n = count_sweep(*dims, keep)
    require(n == expected == count_layers(*dims, keep))
    if keep is solid:
        require(n == macmahon(*dims))
    delta = n - prior**3
    require(v3(delta) == valuation)
    print(f"{label}: {n:,}   difference {delta:,}   v3 = {valuation}")
    return n


def newton(b):
    # At most 8*b distinct projections. The note proves this degree bound.
    values = [0]
    for c in range(1, 8*b + 1):
        dims = (3, 3*b, 3*c)
        keep = first_block(1, b, c)
        n = count_sweep(*dims, keep)
        require(n == count_layers(*dims, keep))
        values.append(n - comb(c+b, b)**3)
    coeff = []
    while values:
        coeff.append(values[0])
        values = [y-x for x, y in zip(values, values[1:])]
    require(coeff[-1] != 0)
    return lambda c: sum(a * comb(c, j) for j, a in enumerate(coeff))


def check_families():
    d1 = newton(1)
    q = (7824, 32070, 53708, 46161, 21830, 5421, 566)
    for c in range(9):
        require(1260*d1(c) == c*(c+1)*sum(a*c**j for j, a in enumerate(q)))
    for c in range(1, 730):
        order = v3(c*(c+1))-1 if c % 3 != 1 else int(c % 9 == 4)
        require(v3(d1(c)) == order)

    d3 = newton(3)
    roots = [a for a in range(27) if d3(a) % 3 == 0]
    triples = {a: tuple(d3(a + 27*t) % 27 for t in range(3)) for a in roots}
    require(triples == {
        0: (0, 3, 24), 2: (15, 24, 24), 4: (0, 24, 3), 6: (3, 3, 3),
        10: (15, 21, 18), 15: (0, 9, 18), 16: (0, 21, 24),
        18: (24, 21, 9), 19: (18, 21, 15), 22: (0, 3, 15),
        24: (18, 9, 0), 25: (24, 3, 18), 26: (12, 24, 9)
    })
    good = [0]
    for m in range(1, 9):
        step = 3**(m+1)
        candidates = range(27) if m == 1 else (
            a + k*step for a in good for k in range(3)
        )
        good = sorted(c for c in candidates if d3(c) % 3**m == 0)
        require(len(good) == (13 if m == 1 else 15))
        if m in (4, 5):
            require(good == [c for c in range(3**(m+2)) if d3(c) % 3**m == 0])
            sharp = [c for c in good if c % 9 in (1, 4)]
            require(sharp == {4: [247, 343, 469, 508], 5: [508, 976, 1801, 1927]}[m])
            print(f"v3 >= {m} for c modulo {3**(m+2)}:", good)
    for b, c, delta, power in [(1, 243, d1, 4), (3, 247, d3, 4), (3, 508, d3, 5)]:
        prior = comb(b+c, b)
        require(prior % 3 != 0)
        n = tested((3, 3*b, 3*c), first_block(1, b, c), prior**3 + delta(c),
                   prior, power, f"blocks (1,{b},{c})")
        if b == 3:
            require(v3(macmahon(3, 9, 3*c) - prior**3) == 5)
        if c == 247:
            require((n - prior**3) % 243 == 81)
        if c == 508:
            require((n - prior**3) % 729 == 486)
    print("Polynomial certificates and residue counts through 3^8 passed.")


def main():
    fourier()
    first_level()
    require(count_sweep(1, 1, 1, sponge) == count_layers(1, 1, 1, sponge) == 2)
    cube = tested((3, 3, 3), solid, 980, 2, 5, "solid 1")
    cut = tested((3, 3, 3), sponge, 274, 2, 0, "sponge 1")
    big = (9, 9, 9)
    require(sum(sponge(*x) for x in product(range(9), repeat=3)) == 400)
    tested(big, solid, macmahon(*big), cube, 9, "solid 2")
    tested(big, sponge, 3537673717008693326, cut, 0, "sponge 2")
    tested(big, first_block(3, 3, 3), 23449462296100319112994, cut, 2, "old holes only")
    seed = (1, 3, 4)
    require(macmahon(*seed) == 35)
    large = (3, 9, 12)
    tested(large, solid, 217233856319480, 35, 5, "solid (1,3,4)")
    tested(large, first_block(*seed), 522631785761, 35, 3, "blocks (1,3,4)")

    def local(x, y, z):
        return (x % 3, y % 3, z % 3).count(1) < 2

    tested(large, local, 899313771430, 35, 0, "per-cell (1,3,4)")
    check_families()
    print("All Menger checks passed.")


if __name__ == "__main__":
    main()
