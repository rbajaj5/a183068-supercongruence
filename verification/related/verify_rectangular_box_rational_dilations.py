"""Check the two rational dilation identities of RECTBOX-M3. Python 3.10+."""

from collections import Counter
from fractions import Fraction
from math import factorial, gcd, lcm, prod

from rectangular_box_levels import evaluate, level_series

DIGITS = 10
HALF = Fraction(1, 2)


def residue(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def valuation(n, prime):
    assert n
    order = 0
    while n % prime == 0:
        order += 1
        n //= prime
    return order


def weighted_product(u, p, prime):
    """Compute S(u), L(u) modulo p^DIGITS and the exact prime order of L(u)."""
    modulus = p**DIGITS
    assert u.denominator > 1 and u.numerator % p == 0
    total, unit, order = 0, 1, 0
    for j in range(1, int(abs(u)) + 1):
        if j % p:
            v = abs(u) - j
            total += j
            unit = unit * pow(residue(v, modulus), j, modulus) % modulus
            order += j * (valuation(v.numerator, prime) - valuation(v.denominator, prime))
    return total, unit, order


def check(p, box, t, triplication=False):
    # Remove any common p-factor while preserving the dilated entries.
    while all(x % p == 0 for x in box):
        t *= p
        box = tuple(x // p for x in box)
    modulus = p**DIGITS
    entries = [p*t*x for x in (*box, -sum(box))]
    if triplication:
        entries.sort(key=lambda u: u % 1 == HALF)
        a, b, c, h = entries
        assert h % 1 == HALF
        assert a % 1 == b % 1 == c % 1 in (Fraction(1, 6), Fraction(5, 6))
        pairs = [a+b, b+c, c+a]
        prime = 3
    else:
        entries.sort(key=lambda u: u % 1)
        a, b, c, h = entries
        pairs = [a+b, a+c, a+h]
        u, v, z = pairs
        assert a % 1 == b % 1 and c % 1 == h % 1
        assert u % 1 != 0 and v % 1 == z % 1 == HALF
        odd = u.denominator
        while odd % 2 == 0:
            odd //= 2
        prime = next(i for i in range(3, odd+1, 2) if odd % i == 0) if odd > 1 else 2

    data = {x: weighted_product(x, p, prime) for x in entries + pairs}
    assert sum(data[x][0] for x in entries) == sum(data[x][0] for x in pairs)
    quotient = prod(data[x][1] for x in entries)
    quotient = quotient * pow(prod(data[x][1] for x in pairs), -1, modulus) % modulus
    order = sum(data[x][2] for x in entries) - sum(data[x][2] for x in pairs)
    if triplication:
        s = (2*a) % 1
        delta = -residue(s, p) % p
        power2 = h * (s - (s+delta)/p)
        power3 = Fraction(p-1, 16)
        assert order >= data[h][0] > 0
        branch = ('triplication', h > 0, a % 1 == Fraction(1, 6), p % 6)
    else:
        quadratic = Fraction(p-1, 2*p)*u**2
        power2 = data[u][0] - quadratic
        power3 = Fraction(0)
        other = data[v][0] + data[z][0]
        height = valuation(u.denominator, prime)
        if prime == 2:
            assert order + power2 == -height*other - quadratic < 0
        else:
            assert order <= -height*other < 0
        branch = ('duplication', prime == 2, t > 0)

    # Clear fractional exponents and kill roots of unity before exponentiating.
    scale = (p-1)*lcm(power2.denominator, power3.denominator)
    assert scale % p
    actual = pow(quotient, scale, modulus)
    actual = actual * pow(2, int(scale*power2), modulus) % modulus
    actual = actual * pow(3, int(scale*power3), modulus) % modulus
    series = level_series(*box, p, DIGITS)
    phi = evaluate(series, residue(t*t, modulus), modulus)
    phi = phi * prod(box) * sum(box) * residue(t**4, modulus) % modulus
    # Order at least two guarantees all terms of degree >= DIGITS disappear.
    assert phi % (p*p) == 0
    expected = sum(residue(Fraction((scale*phi)**k, factorial(k)), modulus)
                   for k in range(DIGITS)) % modulus
    assert actual == expected, (p, box, t, branch, actual, expected)
    return branch


def main():
    counts = Counter()
    for p in (5, 7, 11, 13):
        for d in (*range(4, 23, 2), 1024, 2018):
            if d % p == 0:
                continue
            numerators = range(1, d//2) if d <= 22 else (1,)
            for x in numerators:
                if gcd(x, d//2) != 1:
                    continue
                y = d//2 - x
                boxes = ((x, x, y), (d+x, x, d+y), (d-x, d-y, d-y), (x, x, 2*d+y))
                for box in boxes:
                    for n in (-1, 1, 3):
                        if gcd(n, d) == 1:
                            counts[check(p, box, Fraction(n, d))] += 1
        for r in (1, 5):
            for box in ((r, r, r), (6+r, r, 6+r), (r, 12+r, 9), (r, 3, 6+r)):
                for n in (-1, 1, -5, 7):
                    counts[check(p, box, Fraction(n, 6), triplication=True)] += 1

    dup = sum(n for key, n in counts.items() if key[0] == 'duplication')
    tri = sum(n for key, n in counts.items() if key[0] == 'triplication')
    assert (dup, tri, len(counts)) == (1616, 128, 12)
    print(f"{dup} duplication and {tri} triplication checks passed modulo p^{DIGITS}.")


if __name__ == "__main__":
    main()
