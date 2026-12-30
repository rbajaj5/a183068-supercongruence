"""Finite checks of Morita gamma identities and the RECTBOX-P exclusion tests."""
from array import array
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import factorial, gcd, prod
from pathlib import Path
from subprocess import check_output
from sys import executable

from rectangular_box_fixed import exclusion
from rectangular_box_levels import evaluate, level_series


def residue(q, modulus):
    return q.numerator * pow(q.denominator, -1, modulus) % modulus


def morita(p, modulus):
    # For odd p, the unit product over a full period is -1 modulo p^n.
    # The recurrence contributes another -1, so Gamma_p repeats modulo p^n.
    values = array("L")
    value = 1
    for i in range(modulus):
        values.append(value)
        value = -value * (i if i % p else 1) % modulus
    assert value == 1
    return lambda q: values[residue(q, modulus)]


def check_multiplication(p, modulus, gamma):
    count = 0
    for b in range(3, 22):
        if b % p == 0:
            continue
        for k in range(2, b+1):
            if b % k:
                continue
            for i in range(0, b, k):
                s = Fraction(i, b)
                j = prod(gamma((s+a)/k) for a in range(k))
                j = j * pow(gamma(s), -1, modulus) % modulus
                delta = -residue(s, p) % p
                c = -s + (s+delta)/p
                power = 2*(p-1)*c.denominator
                assert pow(j, power, modulus) == pow(k, int(power*c), modulus), (p, b, k, s)
                if (p, b, k, i) == (7, 18, 2, 2):
                    # For c=1/3, 12*c is integral but is not a multiple of p-1.
                    assert pow(j, 12, p) != pow(k, 4, p)
                count += 1
    return count


def check_differences(p, digits, gamma):
    modulus = p**digits

    def h(q, length):
        u = residue(p*q, modulus)
        value = pow(gamma(1+p*q), length, modulus)
        for j in range(1, length):
            if j % p:
                value = value*pow(u+j, length-j, modulus) % modulus
        return value

    boxes = ((8, 1, 1), (1, 1, 1), (2, 3, 3), (1, 3, 2),
             (6, 1, 1), (7, 1, 1), (4, 3, 3), (10, 1, 3))
    count = 0
    for box in boxes:
        series = level_series(*box, p, digits)
        for b, v in product(range(3, 12), (1, -2, 3, -4)):
            if b % p == 0:
                continue
            t = Fraction(v, b)
            entries = sorted((s*t for s in (*box, -sum(box))), key=lambda q: q.denominator)
            if entries[0].denominator != 1 or entries[1].denominator == 1:
                continue
            x, y, z, _ = entries if entries[0] > 0 else [-q for q in entries]
            length = p*int(x)

            # Exponentiate (6) and cancel the affine term by two differences.
            denominator = h(y, length)*h(z, length)
            actual = h(0, length)*h(y+z, length)*pow(denominator, -1, modulus) % modulus
            u = residue(t, modulus)
            phi = evaluate(series, u*u, modulus)*prod(box)*sum(box)*u**4 % modulus
            # Since v_p(phi)>=2, every term phi^k/k! with k>=digits vanishes.
            assert phi % p**2 == 0
            expected = sum(residue(Fraction(phi**k, factorial(k)), modulus)
                           for k in range(digits))
            assert actual == expected % modulus, (p, box, t)
            count += 1
    return count


def check_span():
    # Compare row reduction with the fractional-part matrix on this finite
    # sample. No inference about transcendence is made from the comparison.
    counts = Counter()
    for b, p in product(range(3, 31), (5, 7, 11, 13, 17, 19)):
        if b % p == 0:
            continue
        units = [u for u in range(1, b) if gcd(u, b) == 1]
        for triple in combinations_with_replacement(range(1, b), 3):
            if sum(triple) % b or gcd(*triple, b) != 1:
                continue
            expected = all(sum(j*u*p % b - j*u % b for j in triple) == 0 for u in units)
            a, c, _ = triple
            reason = exclusion(b, a, c, p, Fraction(1, b))
            assert bool(reason) == expected, (p, b, triple, reason)
            counts[reason] += 1
    assert counts == {None: 6498, "gamma relation span": 260, "complete orbits": 234}
    print(f"{sum(counts.values())} fractional-part matrix comparisons passed: {dict(counts)}.")


def check_cli():
    script = Path(__file__).with_name("rectangular_box_fixed.py")
    for args, expected in (("8 1 1 11 1/8", "gamma relation span"),
                           ("1 1 1 7 1/3", "complete orbits"),
                           ("1 1 1 5 1/2", "Inconclusive"),
                           ("1 1 1 5 1/5", "Excluded")):
        output = check_output([executable, "-B", script, *args.split()], text=True)
        assert expected in output, (args, output)
    print("4 rational dilation CLI checks passed.")


if __name__ == "__main__":
    multiplications = differences = 0
    for prime, precision in ((5, 8), (7, 7), (11, 6)):
        table = morita(prime, prime**precision)
        multiplications += check_multiplication(prime, prime**precision, table)
        differences += check_differences(prime, precision, table)
    assert (multiplications, differences) == (354, 205)
    print(f"{multiplications} Morita multiplication and {differences} difference checks passed.")
    check_span()
    check_cli()
