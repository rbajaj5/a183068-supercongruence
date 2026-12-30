"""Independent finite checks of the rectangular-box fourth-power proof.

Python 3.10+ standard library. See related-results/RectangularBoxFourthPower.md.
Count by rows for tiny boxes and by two factorial formulas at larger scales.
Test each translated square independently by multiplying individual cells.
"""
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb, prod

DEPTH = {2: 10, 3: 7, 5: 4, 7: 3, 11: 3, 13: 2, 17: 2, 19: 2, 23: 2, 29: 2, 31: 2}


def exact(a, b, c):
    """Integer P via a product of binomial quotients."""
    x = prod(comb(i + b + c, b) for i in range(a))
    y = prod(comb(i + b, b) for i in range(a))
    n, rem = divmod(x, y)
    assert not rem
    return n


def hyperfactorials(p, m, limit):
    """For H(n)=product_{i=0}^{n-1} i!, record v_p(H) and unit mod m."""
    v, u = [0], [1]
    fv, fu = 0, 1
    for n in range(1, limit + 1):
        t = n - 1
        if t:
            while t % p == 0:
                fv += 1
                t //= p
            fu = (fu * t) % m
        v.append(v[-1] + fv)
        u.append((u[-1] * fu) % m)

    def count(a, b, c):
        top = (a, b, c, a+b+c)
        bottom = (a+b, b+c, c+a)
        exp = sum(v[i] for i in top) - sum(v[i] for i in bottom)
        unit = prod(u[i] for i in top) * pow(prod(u[i] for i in bottom), -1, m)
        assert exp >= 0
        return exp, unit % m
    return count


def check_arrays():
    """Count plane partitions as chains of bounded weakly decreasing rows."""
    @cache
    def chains(height, cap):
        if not height or not cap:
            return 1
        rows = combinations_with_replacement(range(cap[0] + 1), len(cap))
        return sum(
            chains(height - 1, row)
            for row in (r[::-1] for r in rows)
            if all(x <= y for x, y in zip(row, cap))
        )

    checked = 0
    for a, b, c in product(range(6), repeat=3):
        assert chains(a, (c,) * b) == exact(a, b, c), (a, b, c)
        checked += 1
    return checked


def reciprocal_sum(p, q, m):
    """Compute W directly using unit denominators."""
    return sum(pow(t, -1, m) for t in range(q + 1, 2 * q) if t % p) % m


def check_squares():
    """Test a single translated square without grouping or pairing cells."""
    checked = 0
    for p, depth in ((2, 4), (3, 3), (5, 1), (7, 1), (11, 1)):
        for r in range(1, depth + 1):
            q = p**r
            m = q**4
            w = reciprocal_sum(p, q, m)
            for d, c in product((0, 1, 2, 5, 17, 10**12 + 1), (1, 2, 3, 5)):
                num = den = 1
                for x, y in product(range(1, q + 1), repeat=2):
                    s = d * q + x + y - 1
                    if s % p:
                        num = num * (s + q * c) % m
                        den = den * s % m
                predicted = 1 + q**2 * c * (2*d + 2 + c) * w
                assert (num - den * predicted) % m == 0, (p, r, d, c)
                checked += 1
    return checked


def split(n, p):
    """Return the valuation and remaining unit of a positive integer."""
    assert n > 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e, n


def check_examples():
    assert exact(1, 1, 1) == 2 and exact(2, 2, 2) == 20
    assert exact(1, 3, 4) == 35 and exact(3, 9, 12) == 217_233_856_319_480
    assert split(exact(3, 9, 12) - 35**3, 3)[0] == 5
    delta = exact(6, 6, 6) - 2**6
    assert delta == 1_478_619_421_072 and delta % (6**4) == 160


def run():
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    check_examples()
    arrays, squares = check_arrays(), check_squares()
    modular = direct = quotient_failures = odd_exact = 0
    # 364 unordered positive triples per (prime, level). The maximum
    # hyperfactorial index is (12 + 12 + 12) * q.
    for p, depth in DEPTH.items():
        for r in range(1, depth+1):
            q = p**r
            m = q**4
            w = reciprocal_sum(p, q, m)
            if p == 2:
                assert w % (q*q//2) == q*q//4, (p, r, "W")
            elif p == 3:
                assert w % (q*q) == 0 and w % (3*q*q) != 0, (p, r, "W")
            else:
                assert w % (q*q) == 0, (p, r, "W")
            count = hyperfactorials(p, m, 36*q)
            for a, b, c in combinations_with_replacement(range(1, 13), 3):
                sides = (a, b, c)
                prev = tuple(x*(q//p) for x in sides)
                curr = tuple(x*q for x in sides)
                ev, eu = count(*prev)
                fv, fu = count(*curr)
                assert fv == p*ev, (p, r, sides, "valuation")
                quotient = fu * pow(eu, -p, m) % m
                d = a*b*c*(a+b+c)
                expected = (1 + q*q*d*w) % m
                assert quotient == expected, (p, r, sides, "block identity")
                fails = (p == 2 and a*b*c % 2 == 1)
                assert (quotient != 1) == fails, (p, r, sides, "quotient")
                quotient_failures += int(fails)
                if fails:
                    assert (quotient-1) % (m//2) == m//4
                    assert ev >= 1
                x, y = fu * pow(p, fv, m) % m, eu * pow(p, ev, m) % m
                assert x == pow(y, p, m), (p, r, sides, "count difference")
                modular += 1
                if p <= 7 and r <= 2 and c <= 6:
                    small, big = exact(*prev), exact(*curr)
                    # Check unit parts even when both counts vanish modulo m.
                    se, su = split(small, p)
                    be, bu = split(big, p)
                    assert (se, su % m) == (ev, eu), (p, r, sides, "previous")
                    assert (be, bu % m) == (fv, fu), (p, r, sides, "current")
                    delta = big - small**p
                    assert delta % m == 0, (p, r, sides, "integer difference")
                    if fails:
                        v0, _ = split(exact(*sides), 2)
                        assert split(delta, 2)[0] == q*v0 + 4*r - 2, (r, sides)
                        odd_exact += 1
                    direct += 1

    assert (arrays, squares) == (216, 240)
    assert (modular, direct, quotient_failures, odd_exact) == (14196, 448, 560, 20)
    print(f"{arrays} row counts and {squares} translated squares passed.")
    print(f"{modular:,} modular box steps passed, including {direct} full integer checks.")
    print(f"{quotient_failures} expected quotient exceptions, all at 2 with three odd sides.")
    print(f"{odd_exact} all-odd dyadic difference valuations checked on full integers.")
    print("All examples passed, including the composite counterexample.")


if __name__ == "__main__":
    run()
