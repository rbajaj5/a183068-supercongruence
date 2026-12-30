"""Exact spot checks for fixed boxes. No higher-order prime is assumed.

Test inverse-power moments, finite signed rectangle products and the
rational dilation exclusions. Finite checks do not test transcendence.
"""
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, product
from math import factorial, gcd, isqrt, prod

from rectangular_box_algebraic import _irreducible, candidate, precision
from rectangular_box_levels import evaluate, level_series, prepare, shape
from rectangular_box_valuations import _split

PRIMES = (5, 7, 11, 13, 17, 19)
DIGITS = 12


def residue(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def check_moments():
    boxes = ((1, 1, 1), (1, 2, 4), (2, 3, 7), (1, 5, 19))
    n = 3
    count = 0
    for p in PRIMES:
        series = {b: level_series(*b, p, 14+n) for b in boxes}
        for r in range(2, 13, 2):
            # Z_r(n) = p^(-n) sum_{p does not divide i < p^n} i^(-r).
            # Split lifts as i+b*p^n. After averaging over b and dividing
            # by p^n, the linear term vanishes mod p^n by pairing i,-i.
            # The quadratic average is integral for p>=5. Terms of degree
            # k>=3 have order at least (k-1)n-1 >= n. Thus all later
            # Z_r agree mod p^n. Compute the raw sum mod p^(2n).
            s = sum(pow(i, -r, p**(2*n)) for i in range(1, p**n) if i % p)
            gamma = Fraction(-p**(r+2)*s, p**n*r*(r+2))
            digits = r+2+n - _split(r*(r+2), p)[0]
            modulus = p**digits
            for box, coeff in series.items():
                expected = residue(gamma * shape(*box, r+2), modulus)
                assert coeff[r//2-1] % modulus == expected
                count += 1
    print(f"{count} inverse-power coefficient comparisons passed at n={n}.")


@cache
def block(p, q):
    modulus = p**DIGITS
    u = p*residue(q, modulus)
    result = 1
    for i in range(1, p):
        ratio = 1 - (u*pow(i, -1, modulus))**2
        result = result*pow(ratio, p-i, modulus) % modulus
    return result


def rectangle(p, a, b, c):
    # Delta_a Delta_b f(c) minus the value at zero. Reverse each negative
    # integral step and invert the product for opposite orientations.
    modulus = p**DIGITS
    ratio = 1
    for i in range(min(a, 0), max(a, 0)):
        for j in range(min(b, 0), max(b, 0)):
            s = i+j+1
            ratio *= block(p, c+s)*pow(block(p, s), -1, modulus)
            ratio %= modulus
    return ratio if a*b > 0 else pow(ratio, -1, modulus)


@cache
def coefficients(p, box):
    return level_series(*box, p, DIGITS)


def dilation(p, box, t):
    modulus = p**DIGITS
    u = residue(t, modulus)
    g = evaluate(coefficients(p, box), u*u, modulus)
    assert g
    return g*prod(box)*sum(box)*u**4 % modulus


def check_products():
    counts = Counter()
    for p in PRIMES:
        for box in combinations_with_replacement(range(1, 6), 3):
            if gcd(*box) % p == 0:
                continue
            for d in range(1, 6):
                if d % p == 0:
                    continue
                for v in (-2, -1, 1, 2):
                    if gcd(v, d) != 1:
                        continue
                    t = Fraction(v, d)
                    entries = [s*t for s in (*box, -sum(box))]
                    ordered = sorted(entries, key=lambda q: q.denominator)
                    a, b, c, _ = ordered
                    if b.denominator != 1:
                        continue
                    phi = dilation(p, box, t)
                    assert phi % p**2 == 0
                    # For k >= DIGITS, v_p(phi^k/k!) >= k.
                    exp_phi = sum(residue(Fraction(phi**k, factorial(k)), p**DIGITS)
                                  for k in range(DIGITS))
                    assert rectangle(p, int(a), int(b), c) == exp_phi % p**DIGITS
                    counts["integral" if c.denominator == 1 else
                           "opposite" if a*b < 0 else "same"] += 1
    assert len(counts) == 3
    print(f"{sum(counts.values())} signed rectangle products passed: {dict(counts)}.")


def check_fraction_cycles():
    counts = Counter()
    for p in PRIMES:
        for d in range(3, 14):
            if d % p == 0:
                continue
            for triple in combinations_with_replacement(range(1, d), 3):
                a, b, _ = triple
                if sum(triple) % d or gcd(*triple, d) != 1:
                    continue
                if sorted(p*x % d for x in triple) != list(triple):
                    continue
                cycle = next(k for k in (1, 2, 3) if pow(p, k, d) == 1)
                # Integral fourth entry, then an integral side with the
                # same three fractions on the remaining signed entries.
                for box in (triple, (d, a, b)):
                    for sign in (-1, 1):
                        t = Fraction(sign, d)
                        fractional = [s*t % 1 for s in (*box, -sum(box)) if s % d]
                        assert len(fractional) == 3
                        assert sorted(p*x % 1 for x in fractional) == sorted(fractional)
                        dilation(p, box, t)
                        counts[cycle] += 1
    assert set(counts) == {1, 2, 3}
    print(f"{sum(counts.values())} stable fraction checks passed by cycle length: {dict(counts)}.")


def small_polynomials(height):
    # Independent list for degree <= 2 using the discriminant.
    for a in range(1, height+1):
        for b in range(-height, height+1):
            if gcd(a, b) == 1:
                yield (b, a)
            for c in range(-height, height+1):
                disc = b*b - 4*a*c
                if gcd(a, b, c) == 1 and (disc < 0 or isqrt(disc)**2 != disc):
                    yield (c, b, a)


def lifted(poly, p, digits):
    roots = [0]
    m = 1
    for _ in range(digits):
        roots = [x for r in roots for x in range(r, p*m, m)
                 if evaluate(poly, x, p*m) == 0]
        if not roots:
            break
        m *= p
    return roots


def check_candidates():
    total = matches = 0
    for p, height in product((2, 3, 5, 7), (1, 2)):
        n = precision(p, 2, height)
        m = p**n
        expected = {}
        for poly in small_polynomials(height):
            for x in lifted(poly, p, 2*n):
                assert expected.setdefault(x % m, poly) == poly
        for c in range(m):
            assert candidate(c, p, 2, height) == expected.get(c)
            assert candidate(c-m, p, 2, height) == expected.get(c)
        total += m
        matches += len(expected)

    # At 2, not all roots of X^2+7 modulo 2^n lift.
    poly = (7, 0, 1)
    n = precision(2, 2, 7)
    near = lifted(poly, 2, n)
    real = {x % 2**n for x in lifted(poly, 2, 2*n)}
    assert (len(near), len(real)) == (4, 2)
    for x in near:
        assert (candidate(x, 2, 2, 7) == poly) == (x in real)
    assert _irreducible((2, 0, 0, 0, 1))  # Eisenstein at 2
    assert not _irreducible((4, 0, 5, 0, 1))  # (X^2+1)(X^2+4)
    print(f"{total} bounded residue classes passed, {matches} with candidates.")

    # Subtracting a constant changes G. Exercise individual lower
    # coefficients at positive degree with these centered controls only.
    for p, box, d in ((7, (1, 1, 1), 1), (11, (1, 1, 18), 2)):
        digits = 24
        g = level_series(*box, p, digits)
        g[0] -= evaluate(g, (p+1)**2, p**digits)
        law = prepare(g, p, digits)
        assert len(law.polynomial) == d+1 and law.precision >= precision(p, 2, 4)
        assert all(candidate(x, p, 2, 4) is None for x in law.polynomial[:-1])
        assert candidate(law.polynomial[-1], p, 2, 4) == (-1, 1)
    print("Three lower coefficients of centered controls excluded at degree 2 and height 4.")


if __name__ == "__main__":
    check_moments()
    check_products()
    check_fraction_cycles()
    check_candidates()
