"""Reproduce the checks in RectangularBoxLevelAudit.md using exact arithmetic."""
from itertools import combinations_with_replacement, product
from math import inf, isqrt
from unittest.mock import patch

from rectangular_box_levels import (
    evaluate, level_series, level_valuations, prepare, shape,
)
from rectangular_box_valuations import box_valuations, normalized_log
from verify_rectangular_fourth_power import DEPTH, exact, split


def check_coefficients():
    shapes = fallback = moments = 0
    for p in range(5, 102, 2):
        if any(p % t == 0 for t in range(2, isqrt(p) + 1)):
            continue
        # Calculate both weights independently of the shared fraction routine.
        for e, expected in ((2, -pow(4, -1, p)), (4, pow(12, -1, p))):
            if p <= e + 1:
                continue
            value = sum((p-t) * pow(t, -(p-1-e), p**3) for t in range(1, p))
            assert (value - p**2 * expected) % p**3 == 0, (p, e)
            moments += 1

        # Symmetry and homogeneity let us set the first unit side to 1.
        # Positive representatives also test cancellation before reduction.
        for y, z in product(range(1, p+1), repeat=2):
            if shape(1, y, z, p-1) % p == 0:
                assert p >= 7 and shape(1, y, z, p-3) % p, (p, y, z)
                fallback += 1
            shapes += 1
    assert (moments, shapes, fallback) == (47, 75984, 66)
    print(f"{moments} harmonic weights and {shapes:,} shapes passed, {fallback} needed the second coefficient.")


def check_grids():
    grid = integers = forced = 0
    for p, depth in DEPTH.items():
        levels = list(range(1, depth + 1))
        for sides in combinations_with_replacement(range(1, 13), 3):
            answers = level_valuations(*sides, p, levels)
            for r, got in zip(levels, answers):
                assert got == box_valuations(*sides, p, r)
                grid += 1
                if p <= 7 and r <= 2 and sides[-1] <= 6:
                    q = p**r
                    small = exact(*(s * (q//p) for s in sides))
                    big = exact(*(s * q for s in sides))
                    assert split(big - small**p, p)[0] == got.difference
                    integers += 1
            if p >= 5 and sides[-1] <= 5:
                # Force the polynomial path, keeping every actual S_k intact.
                with patch("rectangular_box_levels.harmonic_square", return_value=0):
                    assert level_valuations(*sides, p, levels) == answers
                forced += len(levels)
    assert (grid, integers, forced) == (14196, 448, 770)
    for p in (16843, 2124679):
        result = level_valuations(1, 1, 1, p, (1, 2, 15))
        assert [x.difference for x in result] == [5, 9, 61]
    assert level_valuations(1, 0, 4, 7, [1]) == [(0, inf, inf)]
    for args in [(1, 1, 1, 4, [1]), (1, 2, 3, 5, [0]), (1, 2, 3, 5, [])]:
        try:
            level_valuations(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    print(f"{grid:,} levels, {integers} full integer pairs, {forced} forced polynomial evaluations passed.")


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def check_factorization(g, p, digits):
    law = prepare(g, p, digits)
    assert law is not None
    product_coeff = multiply(law.unit, law.polynomial)
    assert len(g) == len(product_coeff)
    assert all((a - p**law.content * b) % p**digits == 0 for a, b in zip(g, product_coeff))
    assert law.unit[0] % p and all(v % p == 0 for v in law.unit[1:])
    assert law.polynomial[-1] == 1
    return law


def check_series():
    digits = 18
    count = 0
    boxes = [(1, 1, 1), (1, 2, 4), (1, 1, 18), (2, 3, 5), (1, 3, 4), (5, 7, 11)]
    for p, box in product((5, 7, 11, 13, 17, 19), boxes):
        g = level_series(*box, p, digits)
        law = check_factorization(g, p, digits)
        assert law.content <= p - 1 and len(law.polynomial) <= (p - 3)//2
        for scale in (1, 2, p, p+1, p**2, p**4):
            point = scale**2
            measured = normalized_log(*(scale*a for a in box), p, digits)
            assert measured == evaluate(g, point, p**digits)
            assert law.order(point, p) == split(measured, p)[0]
            count += 1
    assert count == 216
    print(f"{count} independent comparisons of the series at {digits} digits passed.")


def check_nonconstant():
    digits = 18
    # Real box series with their value at (p+1)^2 subtracted. These exercise
    # nonconstant preparation, not hypothetical values of a prime.
    for p, box, expected in [(7, (1, 1, 1), (6, 1)), (11, (1, 1, 18), (8, 2))]:
        g = level_series(*box, p, digits)
        center = normalized_log(*((p+1)*a for a in box), p, digits)
        g[0] -= center
        law = check_factorization(g, p, digits)
        assert (law.content, len(law.polynomial)-1) == expected
        assert law.order((p+1)**2, p) is None
        for scale in (1, p, p**2, p**3):
            delta = (normalized_log(*(scale*a for a in box), p, digits) - center) % p**digits
            assert law.order(scale**2, p) == split(delta, p)[0]
        assert (law.order(1, p), law.order(p**2, p)) == (expected[0]+1, expected[0])
        print(f"Centered p={p} series passed, content {expected[0]}, degree {expected[1]}.")

    # A repeated root, a zero root, and a pair outside Q_7 (3 is nonsquare).
    p = 7
    w = multiply(multiply([0, 1], [64**2, -128, 1]), [-3, 0, 1])
    f = multiply(w, [3*p**4, -2*p**5, p**7])
    law = check_factorization(f, p, digits)
    assert list(law.polynomial) == [c % p**law.precision for c in w]
    assert law.order(1, p) == 6 and law.order(7**4, p) == 8
    assert law.order(64, p) is None and law.order(0, p) is None
    assert prepare([0, p**digits], p, digits) is None
    print("Repeated, zero and nonsplit polynomial factors and precision boundaries passed.")


def check_precision_retry():
    # A constructed series, independent of the MacMahon claims. The repeated
    # root lies close to the point for r=2 after one common p-factor.
    p = 11
    alpha = p**4 + p**9
    f = [p**8]
    for _ in range(3):
        f = multiply(f, [-alpha, 1])
    precisions = []

    def constructed_series(x, y, z, prime, digits):
        assert (x, y, z, prime) == (1, 2, 3, p)
        precisions.append(digits)
        return [c % p**digits for c in f]

    with patch("rectangular_box_levels.harmonic_square", return_value=0), \
         patch("rectangular_box_levels.level_series", side_effect=constructed_series):
        rows = level_valuations(p, 2*p, 3*p, p, (2, 1, 2, 3))
    assert precisions == [8, 16, 32, 64]
    assert [r.quotient_minus_one for r in rows] == [43, 18, 43, 32]
    print("Constructed precision retry passed through 64 digits.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    check_coefficients()
    check_grids()
    check_series()
    check_nonconstant()
    check_precision_retry()
