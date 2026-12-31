"""Finite checks for system/. Run from the repository root with Python 3.10+."""

from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm

from ene import coordinates, cycle_product, divide, from_ghosts, ghosts, multiply, star, strip
from related.verify_box_tripling_comparisons import box, three
from related.verify_jacobian_euler_orbit_bridge import divisors, orbit_numerators
from related.verify_rectangular_boxes_at_3 import (
    MODULUS, box_parts, exact_box, hyperfactorial_table, v3,
)
from verify_a183068 import a


def cycles(x):
    b = [0]
    for n, t in enumerate(orbit_numerators(x)[1:], start=1):
        q, rem = divmod(t, n)
        assert rem == 0 and q > 0, (n, q, rem)
        b.append(q)
    return b


def check_series():
    limit = 24
    x = [0] + [a(n) for n in range(1, limit+1)]
    hx, bx = from_ghosts(x), cycles(x)
    assert hx[:3] == [1, -26, -1285] and bx[2] == 1610
    assert all(bx[n] % n == 0 for n in range(1, limit+1))
    normalized = from_ghosts([0] + [value - 25 for value in x[1:]])
    assert normalized[1] == -1
    for box in [(1, 1, 1), (1, 3, 4)]:
        y = [0] + [exact_box(*(n*t for t in box)) for n in range(1, limit+1)]
        z = [i*j for i, j in zip(x, y, strict=True)]
        hy, by, bz = from_ghosts(y), cycles(y), cycles(z)
        hz = star(hx, hy)
        assert ghosts(hz) == z and cycle_product(bx, by) == bz
        assert bz[3] == (198123316 if box[1] == 1 else 43917444619254873030)
        for h in (hx, hy, hz, normalized):
            assert all(t.denominator == 1 for t in h)
        for p in (2, 3, 5, 7):
            cx, cy, cz, cn = (coordinates(h, p) for h in (hx, hy, hz, normalized))
            for n in range(1, limit+1):
                u, q = strip(n, p)
                for w, b, c in [(x, bx, cx), (y, by, cy), (z, bz, cz)]:
                    prev = w[n//p] if q > 1 else 0
                    assert q*c[n] == w[n]-prev
                    assert c[n] == sum(d*b[d*q] for d in divisors(u))
                if q > 1:
                    j = n//p
                    assert cx[n] == cn[n] and cx[n] % q == 0
                    assert (y[n]-y[j]**p) % q**4 == 0
                    assert cz[n] == x[j]*cy[n] + y[j]*cx[n] + q*cx[n]*cy[n]
        if box[1] == 1:
            assert (y[2]-y[1], y[2]-y[1]**2) == (18, 16)
            assert (y[3]-y[1], y[3]-y[1]**3) == (978, 972)
    print("Series, cycles and displacements through degree 24 at 2, 3, 5, 7 passed.")


def factor_ghosts(p, m, limit):
    u, q = strip(m, p)
    return [0] + [q if strip(k, p)[0] == u and k >= m else 0 for k in range(1, limit+1)]


def check_incidence():
    limit = 36
    count = 0
    for p in (2, 3, 5, 7):
        # Recover each E by recursion, then use its actual coefficients in D_p.
        basis = {m: factor_ghosts(p, m, limit) for m in range(1, limit+1)}
        for m, g in basis.items():
            h = from_ghosts(g)
            assert all(t.denominator % p != 0 for t in h)
            assert coordinates(h, p) == [int(i == m) for i in range(limit+1)]
        for m, n in product(basis, repeat=2):
            u, q = strip(m, p)
            v, t = strip(n, p)
            direct = [i*j for i, j in zip(basis[m], basis[n], strict=True)]
            expected = [0]*(limit+1)
            if u == v:
                expected = [gcd(q, t)*i for i in basis[lcm(m, n)]]
            assert direct == expected, (p, m, n)
            count += 1
        # Same normalized first jet, different depth at p.
        unit = [1, -1] + [0]*(limit-1)
        extra = [1] + [0]*limit
        extra[p] = -1
        assert coordinates(unit, p)[p] == 0
        assert coordinates(multiply(unit, extra), p)[p] == 1
        assert ghosts(extra) != ghosts([1] + [0]*limit)
        assert all(g % p == 0 for g in ghosts(extra))
    three = [1, -3, 3, -1]
    assert (ghosts(three)[2], ghosts(star(three, three))[1],
            ghosts(multiply(three, three))[1]) == (3, 9, 6)
    print(f"{count} pairs of framed factors through degree {limit} passed.")


def check_mixed():
    # All ordered-by-size triples up to 10. Exact data mod 3^60 suffice
    # because s+r <= 8. Require a nonzero leading digit, including its sign.
    levels = 6
    table = hyperfactorial_table(30 * 3**levels)
    ar = [a(3**r) % MODULUS for r in range(levels+1)]
    counts = Counter()
    for box in combinations_with_replacement(range(1, 11), 3):
        b0 = exact_box(*box)
        if b0 % 3 == 0:
            continue
        s = v3(b0**3-b0)
        if s not in (1, 2):
            continue
        digit = ((b0**3-b0)//3**s) % 3
        previous = b0 % MODULUS
        for r in range(1, levels+1):
            order, current = box_parts(*(t*3**r for t in box), *table)
            assert order == 0
            assert (current-previous**3) % 3**(4*r+1) == 0
            step = 3**(s+r-1)
            assert (current-previous) % (3*step) == digit*step
            mixed = ar[r]*current - ar[r-1]*previous
            assert mixed % (3*step) == (26*digit % 3)*step, (box, r)
            previous = current
            counts[s] += 1
    assert counts == {1: 402, 2: 162}
    print(f"Mixed leading digits at 3 passed for {sum(counts.values())} box steps.")


def check_cross():
    """Build the cross series directly and recover its coordinates by division."""
    def ray(values):
        x = [0]*10
        x[1], x[3], x[9] = values
        return from_ghosts(x)

    def cube(h):
        return star(h, star(h, h))

    def four(h):
        return box(h, h, 4*h)**2 * box(h, h, 6*h), box(h, 3*h, 4*h)

    def gaps(h):
        return three(h, 7, 7), three(h, 2, 11)

    for pair, slope, offset in [(four, 6, 1), (gaps, 8, 4)]:
        x, y = zip(*(pair(3**r) for r in range(4)))
        top = star(ray(x[1:]), cube(ray(y[:-1])))
        bottom = star(ray(y[1:]), cube(ray(x[:-1])))
        w = divide(top, bottom)
        assert all(t.denominator % 3 for t in w)
        c = coordinates(w, 3)
        assert all(c[i] == 0 for i in range(10) if i not in (1, 3, 9))
        for j in range(3):
            cross = x[j+1]*y[j]**3 - y[j+1]*x[j]**3
            assert ghosts(w)[3**j] == cross
            assert v3(cross) == slope*(j+1) + offset
            value = c[3**j]
            assert value.denominator == 1
            assert v3(value.numerator) == (slope if j == 0 else (slope-1)*j) + offset
    print("Three- and four-dent displacements passed at indices 1, 3 and 9.")


def gf4(x, y):
    """Low bit constant, high bit theta, theta^2 = theta+1."""
    z = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
    return z ^ 7 if z & 4 else z


def check_geometry():
    # Two distinct leg positions give the same value at z=3 on P^1/F5.
    assert (3-0) % 5 == 3*(3-2) % 5
    assert [t % 5 for t in star([1, -3, 0], [1, -2, 0])] == [1, 4, 0]
    # Test the 5 lines over F4 against all 16 rows. A row fails iff
    # vanishing changes on Frobenius twisting.
    field = range(4)
    lines = [(1, d) for d in field] + [(0, 1)]
    stable = []
    for x, y in lines:
        def vanishes(u, v):
            return gf4(u, x) == gf4(v, y)
        failures = [(u, v) for u, v in product(field, repeat=2)
                    if vanishes(u, v) != vanishes(gf4(u, u), gf4(v, v))]
        if not failures:
            stable.append((x, y))
    assert stable == [(1, 0), (1, 1), (0, 1)]
    for d in (0, 2):
        # Rows of P_d. In this field subtraction is XOR.
        (a0, b0), (c0, d0) = matrix = ((1, 0), (d, 0))
        square = tuple(tuple(gf4(u, x) ^ gf4(v, y) for x, y in zip(*matrix))
                       for u, v in matrix)
        assert square == matrix
        trace, det = a0 ^ d0, gf4(a0, d0) ^ gf4(b0, c0)
        assert (1, trace, det) == (1, 1, 0)
        assert ((1, d) in stable) == (d == 0)
    assert gf4(2, 2) ^ 2 == 1
    # Condition on invertibility of the XOR sum of 2x2 binary matrices.
    invertible = {x for x in range(16)
                  if ((x & 1)*(x >> 3)) ^ (((x >> 1) & 1)*((x >> 2) & 1))}
    triples = [(x, y, z) for x, y, z in product(range(16), repeat=3)
               if x ^ y ^ z in invertible]
    assert len(triples) == 1536
    for i, j in ((0, 1), (1, 2), (0, 2)):
        counts = Counter((t[i], t[j]) for t in triples)
        assert len(counts) == 256 and set(counts.values()) == {6}
    assert Fraction(16, len(invertible)) == Fraction(8, 3)
    assert (3**3 - 1 - 2**3)//3 % 3 == 0
    print("Fiber, F4 descent, finite carry and conditional information controls passed.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so all assertions are active.")
    check_series()
    check_incidence()
    check_mixed()
    check_cross()
    check_geometry()
