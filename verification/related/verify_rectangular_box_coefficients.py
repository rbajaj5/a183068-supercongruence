"""Independent checks for the rectangular box coefficient formulas."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import factorial, isqrt, prod
from random import Random
from unittest.mock import patch

import rectangular_box_coefficients as coeff
from rectangular_box_levels import evaluate, level_series, prepare
from verify_rectangular_fourth_power import exact


def check_boxes():
    count = direct = 0
    for p in (5, 7, 11, 13, 17, 19, 23, 29, 31):
        for sides in combinations_with_replacement(range(1, 7), 3):
            mu, w = coeff.box_coefficients(*sides, p, 10, samples=True)
            expected = coeff.box_coefficients(*sides, p, 10)
            assert (mu, w) == expected == (4, (1,)), (sides, p)
            count += 1
            if p <= 11 and sides[-1] <= 3:
                d = prod(sides) * sum(sides)
                values = coeff._samples(sides, p, (p-3)//2, p)
                for i, value in enumerate(values, 1):
                    big = exact(*(p*i*a for a in sides))
                    small = exact(*(i*a for a in sides))
                    ratio = Fraction(big - small**p, d*i**4 * small**p)
                    assert value == ratio.numerator * pow(ratio.denominator, -1, p**p) % p**p
                    direct += 1
    assert (count, direct) == (504, 70)
    for p, mu in ((2, 2), (3, 4), (16843, 5), (2124679, 5)):
        assert coeff.box_coefficients(1, 1, 1, p, 20) == (mu, (1,))
    assert coeff.box_coefficients(7, 14, 28, 7, 10, samples=True) == (4, (1,))
    for args in [(0, 1, 2, 7, 3), (1, 2, 3, 4, 3), (1, 2, 3, 5, 0)]:
        try:
            coeff.box_coefficients(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    print("504 box comparisons, 70 exact rational samples and small/exceptional prime cases passed.")


def exponential_series(box, p, digits):
    """Independent B via exp(D T^2 G) using the previous moment series."""
    modulus = p**digits
    # The extra digits cover the largest possible factorial denominator.
    g = level_series(*box, p, 2*digits)
    size = prod(box) * sum(box)
    power = [1]
    b = [0] * digits
    for s in range(1, digits//2 + 2):
        length = digits - 2*(s-1)
        if length <= 0:
            break
        power = [sum(power[i]*g[j-i] for i in range(min(len(power), j+1)))
                 for j in range(length)]
        for i, a in enumerate(power):
            value = Fraction(a * size**(s-1), factorial(s))
            b[i+2*(s-1)] += value.numerator * pow(value.denominator, -1, modulus)
    return [a % modulus for a in b]


def check_interpolation():
    comparisons = 0
    for p, box in product((5, 7, 11, 13), ((1, 1, 1), (1, 2, 4), (1, 1, 18))):
        digits = 22
        b = exponential_series(box, p, digits)
        for n in (5, 7, 10, 13, 18, 22):
            m = coeff.sample_count(p, n)
            values = coeff._samples(box, p, m, n)
            recovered = coeff.interpolate(values, p, n)
            assert recovered + [0]*(digits-m) == [c % p**n for c in b], (box, p, n)
            comparisons += 1

    for p, box, mu, d in ((7, (1, 1, 1), 6, 1), (11, (1, 1, 18), 8, 2)):
        # Center the actual B series as a test of positive degree.
        def centered(m, n):
            guard = max(coeff._loss(i, m, p) for i in range(1, m+1))
            values = coeff._samples(box, p, max(m, p+1), n + guard)
            return [c - values[p] for c in values[:m]]

        b = exponential_series(box, p, mu+14)
        b[0] -= evaluate(b, (p+1)**2, p**(mu+14))
        law = prepare(b, p, mu+14)
        assert (law.content, len(law.polynomial)-1) == (mu, d)
        for n in (1, 2, 4, 8, 10, 14):
            content, poly = coeff.recover(centered, p, n)
            assert content == mu and poly == tuple(t % p**n for t in law.polynomial)
        print(f"Centered B at {p} passed, mu={mu}, W mod p^14 = {poly}")
    assert comparisons == 72
    print("72 interpolation comparisons through 22 digits passed.")


def check_determinants():
    # Known degree, prescribed content and random higher terms obeying f(j).
    rng = Random(183068)
    checked = 0
    for p in (7, 11, 13, 17):
        k = (p-3)//2
        for mu in range(6, p):
            for d in range(1, (mu-4)//2 + 1):
                for n in (1, 2, 4, 7):
                    modulus = p**(mu+n)
                    f = []
                    for j in range(mu+n):
                        order = max(mu + (j > d), min(2*j + 4, j+k+3))
                        f.append(p**order * rng.randrange(modulus) % modulus)
                    f[d] = p**mu * rng.randrange(1, p)
                    prepared = prepare(f, p, mu+n)
                    expected = prepared.polynomial
                    assert coeff.from_polynomial(f, p, mu, d, n) == expected
                    got = coeff.recover(
                        lambda m, prec: [evaluate(f, i*i, p**(prec + coeff._loss(i, m, p)))
                                         for i in range(1, m+1)], p, n)
                    assert got == (mu, expected)
                    checked += 1
    # Repeated and zero roots with a nonconstant unit. Force the fast
    # dispatcher to exercise its precision increase on a constructed G.
    p = 17
    root = 1 + p**3
    w = [0, root**2, -2*root, 1]
    mu = 10
    f = [p**mu * (u + p**2*v) for u, v in zip(w+[0], [0]+w)]
    with patch.object(coeff, "harmonic_square", return_value=0), \
         patch("rectangular_box_levels.level_series",
               side_effect=lambda x, y, z, prime, n: [c % prime**n for c in f]):
        got = coeff.box_coefficients(1, 1, 1, p, 12)
    assert got == (mu, tuple(c % p**12 for c in w))
    print(f"{checked} determinant comparisons and the multiple-root retry passed.")


def check_quadric():
    # Check the two power sums directly via Newton recurrences on the
    # quadric. This does not posit a higher-order Wolstenholme prime.
    pairs = 0
    for p in range(11, 152):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        missing = set(range(2, (p-5)//2 + 1))
        for ell in range(p):
            # N=1. Each monomial L^(2a) has a distinct exponent below p.
            four = [4, 0, 0, 3*ell]
            three = [3, 0, 8]
            for i in range(4, p):
                four.append((ell*four[-3] - four[-4]) % p)
            for i in range(3, (p+1)//2):
                three.append((4*three[-2] + ell**2 * three[-3]) % p)
            missing = {j for j in missing if four[2*j+4] == three[j+2]}
            if not missing:
                break
        assert not missing, (p, missing)
        pairs += (p-5)//2 - 1
    print(f"{pairs} quadric nonvanishing checks passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    check_boxes()
    check_interpolation()
    check_determinants()
    check_quadric()
