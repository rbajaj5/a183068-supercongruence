"""Exact checks for related-results/BoxTriplingComparisons.md. Python 3.10+.

Run from the repository root. No third-party packages or network access.
"""

from collections import defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, combinations_with_replacement, permutations
from math import comb, factorial, prod


def divide(n, d):
    q, remainder = divmod(n, d)
    assert not remainder
    return q


def vp(n, p=3):
    """Order of a nonzero integer, including negative integers."""
    assert n
    order = 0
    while n % p == 0:
        n //= p
        order += 1
    return order


@cache
def box(a, b, c):
    """MacMahon by rows, independently of the paired unit product."""
    return divide(prod(comb(b + c + i, b) for i in range(a)),
                  prod(comb(b + i, b) for i in range(a)))


def symmetric(h, c):
    top = bottom = 1
    for i in range(1, h + 1):
        for j in range(i, h + 1):
            top *= c + i + j - 1
            bottom *= i + j - 1
    return divide(top, bottom)


def vandermonde(points):
    return prod(y - x for x, y in combinations(points, 2))


def dents(h, positions):
    """Full expanded Vandermondes, including within-block factors."""
    points = [h * (s - 1) + i for s in positions for i in range(1, h + 1)]
    return divide(vandermonde(points), vandermonde(range(1, len(points) + 1)))


@cache
def block(h, d):
    return prod((h * d + j) ** (h - abs(j)) for j in range(1 - h, h))


def three(h, a, b):
    return divide(block(h, a) * block(h, b) * block(h, a + b),
                  block(h, 1)**2 * block(h, 2))


def check_four():
    old_m, old_f, old_b = 35, 175, 35
    for r in range(6):
        h = 3**r
        m = box(h, 3*h, 4*h)
        f = box(h, h, 4*h)**2 * box(h, h, 6*h)
        b = box(h, h, 4*h) * symmetric(h, 6*h)
        gamma = Fraction(comb(8*h, 2*h), comb(4*h, h))
        assert b**2 == gamma * f
        if r <= 3:
            assert m == dents(h, (1, 2, 3, 8))
            assert f == dents(h, (1, 3, 6, 8))
            # Double the shifted highest weight and the Weyl vector.
            y = list(range(1, 4*h, 2))
            x = [u + (2*h if i < h else 4*h) for i, u in enumerate(y)]
            assert (prod(x) * vandermonde([u*u for u in x])
                    == b * prod(y) * vandermonde([u*u for u in y]))
        if r == 0:
            assert (m, f, b) == (old_m, old_f, old_b)
            continue
        cross = f * old_m**3 - m * old_f**3
        if r == 1:
            assert (m, f) == (217233856319480, 1701483029206760800000)
            assert cross == 72949920639541157086875000
        assert vp(b - old_b**3) == 1
        assert vp(m - old_m**3) == vp(f - old_f**3) == 4*r + 1
        assert vp(cross) == 6*r + 1
        assert (cross - 3 * h**6 * m * old_f**3) % (9 * h**6) == 0
        old_m, old_f, old_b = m, f, b
    print("Four dents, symmetric products and leading +1 passed through r=5.")


def invariants(a, b):
    return a*a + a*b + b*b, (a*b*(a+b))**2


def compare_gaps(left, right, depth):
    norm, d = invariants(*left)
    other_norm, other_d = invariants(*right)
    assert norm == other_norm and d != other_d
    assert vp(d - other_d) >= (5 if norm % 3 == 0 else 2)
    old_x, old_y = three(1, *left), three(1, *right)
    correction = vp(old_x) + vp(old_y)
    for r in range(1, depth + 1):
        h = 3**r
        x, y = three(h, *left), three(h, *right)
        if depth == 5 and r <= 3:
            for (a, b), count in [(left, x), (right, y)]:
                assert count == dents(h, (1, a + 1, a + b + 1))
        den = y * old_x**3
        cross = x * old_y**3 - den
        assert vp(den) == h * correction
        assert vp(cross) == 8*r - 1 + vp(d - other_d) + h * correction
        if left == (7, 7) and right == (2, 11):
            assert vp(cross) == 8*r + 4
            assert (cross + 3**(8*r + 4) * den) % 3**(8*r + 5) == 0
        old_x, old_y = x, y


def check_three():
    compare_gaps((7, 7), (2, 11), 5)
    compare_gaps((5, 6), (1, 9), 5)
    groups = defaultdict(list)
    for gaps in combinations_with_replacement(range(1, 36), 2):
        groups[invariants(*gaps)[0]].append(gaps)
    steps = 0
    for group in groups.values():
        for left, right in combinations(group, 2):
            compare_gaps(left, right, 3)
            steps += 3
    assert steps == 252
    print("Three dents, leading -1 and nonunit example passed through r=5.")
    print(f"Equal norms with gaps 1..35, r=1..3: {steps} comparisons.")


def check_weighted_sums():
    total = 0
    for p in (3, 5, 7, 11, 13):
        for r in (1, 2, 3):
            h = p**r
            for k in range(1, 28):
                precision = p**(2*r + vp(2*k + 1, p))
                a = sum((h-j) * pow(j, -2*k, precision)
                        for j in range(1, h) if j % p) % precision
                assert (a != 0) == (2*k % (p-1) == 0)
                if a:
                    assert vp(a, p) == 2*r - 1 + vp(2*k + 1, p)
                if p == 3 and k <= 3:
                    assert a == ((2*k+1) * h*h // 3) % precision
                total += 1
    print(f"Weighted sums, five primes, r=1..3, k=1..27: {total} checks.")


def finite_product(p, m, h, modulus):
    # Compute the original integer box counts first. Reduce only the
    # outer product, with inverses for the odd-index factors.
    value = 1
    for j in range(2*m + 1):
        count = box(h, h, h*p*j)
        assert count % p
        power = (-1)**j * comb(2*m, j)
        value = value * pow(count, power, modulus) % modulus
    return value


def check_differences():
    sharp = strict = 0
    for p, depth, limit in [(3, 4, 27), (5, 2, 21), (7, 2, 21),
                            (11, 2, 21), (13, 2, 21)]:
        for r in range(1, depth + 1):
            h = p**r
            for m in range(1, limit + 1):
                b = (2*m + 2)*r + 2*m - 1 + vp(factorial(2*m+1)//m, p)
                modulus = p**(b + 2)
                new = finite_product(p, m, h, modulus)
                old = finite_product(p, m, h//p, modulus)
                defect = (new * pow(old, -p, modulus) - 1) % modulus
                assert defect % p**b == 0, (p, m, r)
                if 2*m % (p-1) == 0:
                    assert defect % p**(b+1) != 0, (p, m, r)
                    sharp += 1
                else:
                    assert defect % p**(b+1) == 0, (p, m, r)
                    strict += 1
                if (p, m, r) == (5, 1, 1):
                    assert b == 5 and vp(defect, p) == 6
    print(f"Finite differences at 3, 5, 7, 11, 13: {sharp} sharp, {strict} strict.")


@cache
def lower(word):
    if not word:
        return 1
    return sum(lower(word[:i] + word[i+1:]) for i, x in enumerate(word)
               if all(y > x for y in word[:i]))


@cache
def below(word):
    """Independent enumeration by adjacent descents, including word."""
    result = {word}
    for i in range(len(word)-1):
        if word[i] > word[i+1]:
            result.update(below(word[:i] + word[i:i+2][::-1] + word[i+2:]))
    return frozenset(result)


def chains(top, height):
    counts = dict.fromkeys(below(top), 1)
    for _ in range(1, height):
        counts = {t: sum(counts[s] for s in below(t)) for t in counts}
    return sum(counts.values())


def check_braids():
    words = set(permutations("111222333"))
    assert words == below(tuple("333222111"))
    assert len(words) == 1680
    assert all(lower(w) == len(below(w)) for w in words)
    assert sum(lower(w) for w in words) == 326162
    triples = sum(lower(w) * lower(w[::-1]) for w in words)
    assert triples == chains(tuple("333222111"), 3) == 22475980
    assert chains(tuple("321"), 1) == 6
    assert (triples - 6**3) % 3 == 1
    for a, b, c in [(1, 3, 4), (2, 2, 2), (3, 1, 4)]:
        for h in (1, 3):
            top = tuple("2" * (b*h) + "1" * (a*h))
            assert chains(top, c*h) == box(a*h, b*h, c*h)
    print("Two-bundle controls passed. Both half-twist counts give 22,475,980.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that the assertions are checked.")
    check_four()
    check_three()
    check_weighted_sums()
    check_differences()
    check_braids()
