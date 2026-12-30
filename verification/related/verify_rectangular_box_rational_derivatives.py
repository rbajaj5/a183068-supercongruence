"""Exact checks of RECTBOX-R5, including its cyclotomic Fourier formula."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement
from math import comb, gcd

from rectangular_box_recurrence import numerator_series

DIGITS = 8


def terms(box):
    x, y, z = box
    return [(k, k*k) for k in (x, y, z, x+y+z)] + [
        (k, -k*k) for k in (x+y, x+z, y+z)]


def cyclic_product(a, b, modulus):
    """Multiply in (Z/modulus)[X]/(X^len(a)-1)."""
    out = [0]*len(a)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            out[(i+j) % len(a)] += u*v
    return [x % modulus for x in out]


@cache
def fourier_values(p, b):
    """Compute psi(r/b) by tracing a p-adic logarithm over b-th roots."""
    assert gcd(p, b) == 1
    modulus = p**DIGITS
    one = [1] + [0]*(b-1)
    # At nontrivial roots this polynomial represents 1/(1-X).
    inv = [(b-1-i)*pow(b, -1, modulus) % modulus for i in range(b)]
    # U = ((1-X^p)-(1-X)^p) / (p*(1-X)^p).
    u = [0]*b
    for i in range(1, p):
        u[i % b] += (-1)**(i+1)*(comb(p, i)//p)
    for _ in range(p):
        u = cyclic_product(u, inv, modulus)
    logarithm = [0]*b
    power = one
    for i in range(1, 2*DIGITS+1):
        power = cyclic_product(power, u, modulus)
        coeff = Fraction((-p)**(i-1), i)
        c = coeff.numerator*pow(coeff.denominator, -1, modulus)
        logarithm = [(v+c*w) % modulus for v, w in zip(logarithm, power)]
    # Sum (1-zeta^(-r))*L(zeta). The root 1 contributes zero.
    return tuple(b*(logarithm[0]-v) % modulus for v in logarithm)


def fourier_derivative(p, box, a, b):
    modulus = p**DIGITS
    psi = fourier_values(p, b)
    result = 0
    for k, weight in terms(box):
        steps, r = divmod(p*a*k, b)
        shift = sum(b*pow(i, -1, modulus)
                    for i in range(r, r+b*steps, b) if i % p)
        result += weight*(psi[r]+shift)
    return p*p*(result % modulus)


def check_derivatives():
    count = integral = 0
    for p in (5, 7, 11, 13):
        mod = p**(DIGITS+2)
        for box in ((1, 1, 1), (1, 2, 3), (2, 4, 5), (1, 8, 13), (6, 12, 18)):
            coeff = numerator_series(box, p, DIGITS+2)
            for b in (*range(1, 18), 24, 25, 27, 32, 35, 36, 40, 45, 72):
                if b % p == 0:
                    continue
                for a in (1, 2, 7):
                    if gcd(a, b) != 1:
                        continue
                    actual = fourier_derivative(p, box, a, b)
                    t = a*pow(b, -1, mod) % mod
                    expected = sum(v*pow(t, j, mod) for j, v in enumerate(coeff)) % mod
                    assert actual == expected, (p, box, a, b, actual, expected)
                    count += 1
                    if gcd(*box) % b == 0:
                        exact = p*p*sum(w*sum(Fraction(1, j)
                            for j in range(1, p*a*k//b) if j % p) for k, w in terms(box))
                        assert exact > 0
                        assert exact.numerator*pow(exact.denominator, -1, mod) % mod == actual
                        integral += 1
    return count, integral


def unsigned_class(k, modulus):
    return min(k % modulus, -k % modulus)


def check_prime_power(box, ell, e):
    """Test the valuation and the character obstruction independently."""
    q = ell**e
    weights = terms(box)
    if all(k % ell for k, _ in weights):
        return None
    signed = (*box, -sum(box))
    divisible = [n for n in signed if n % ell == 0]
    valuation = 0
    for k, c in weights:
        # Ramanujan sums divided by phi(ell^j), scaled by ell-1.
        ramanujan = sum(ell-1 if k % ell**j == 0 else
                        -1 if k % ell**(j-1) == 0 else 0 for j in range(1, e+1))
        weight = (ell-1)*sum(k % ell**j == 0 for j in range(1, e+1)) + (k % q == 0)
        assert ramanujan == weight-1
        valuation += c*ramanujan
    if len(divisible) != 2 or e == 1 or q == 4:
        assert valuation != 0
        return 'valuation'
    alpha, beta = divisible
    masses = Counter()
    for k, c in weights:
        if k % ell:
            masses[unsigned_class(k, q)] += c
    assert sum(masses.values()) == 2*alpha*beta
    # A primitive even character detects a failure to be constant on a fiber.
    assert any(masses[r] != masses[unsigned_class(r+q//ell, q)]
               for r in range(q) if r % ell)
    return 'dyadic' if ell == 2 else 'odd'


def check_mixed(box, b, ell, other):
    """Choose two distinct divisibility patterns before applying valuations."""
    signed = (*box, -sum(box))
    pairs = [{i for i, x in enumerate(signed) if x % prime == 0}
             for prime in (ell, other)]
    if any(len(s) != 2 for s in pairs) or pairs[0] == pairs[1]:
        return 0
    weights = terms(box)
    common = [k for k, _ in weights if k % ell and k % other]
    assert len(common) == 2
    den = [b//gcd(k, b) for k, _ in weights]
    for k in common:
        start = b//gcd(k, b)
        d = max(v for v in den if v % start == 0)
        assert d % 4 != 2 and d % other**2 == 0
        group = [(j, c) for (j, c), v in zip(weights, den) if d == v]
        assert len(group) == 1 or (len(group) == 2 and
            (group[0][0] != group[1][0] or group[0][1] == group[1][1]))
    return len(common)


def check_obstructions():
    counts = Counter()
    for box in combinations_with_replacement(range(1, 21), 3):
        if gcd(*box) != 1:
            continue
        for ell, max_e in ((2, 6), (3, 4), (5, 3), (7, 2)):
            for e in range(1, max_e+1):
                case = check_prime_power(box, ell, e)
                if case:
                    counts[case] += 1
        for b in (5, 7, 11, 13, 25, 35, 55, 77):
            if all(gcd(k, b) == 1 for k, _ in terms(box)):
                mass = Counter()
                for k, c in terms(box):
                    mass[unsigned_class(k, b)] += c
                assert any(mass.values())
                counts['units'] += 1
        for b, ell, other in ((72, 2, 3), (360, 2, 3), (1125, 3, 5), (1225, 5, 7)):
            counts['mixed'] += check_mixed(box, b, ell, other)
    return counts


if __name__ == '__main__':
    n, positive = check_derivatives()
    print(f'{n} Fourier comparisons modulo p^{DIGITS+2}, {positive} positive rational values.')
    print('Obstructions:', dict(check_obstructions()))
