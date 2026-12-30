"""Finite checks of elementary expression prefixes. No transcendence oracle."""
from fractions import Fraction
from itertools import product
from math import factorial

from rectangular_box_expression_ops import combine
from rectangular_box_expressions import (
    branch_bound,
    expression_tables,
    filter_roots,
    hits,
    match,
)
from rectangular_box_levels import evaluate, level_series, prepare

PRIMES = (2, 3, 5, 7)
DIGITS = 7


def residue(x, modulus):
    return (x.numerator * pow(x.denominator, -1, modulus)) % modulus


def multiply(a, b, modulus):
    out = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return tuple(x % modulus for x in out)


def poly(roots, modulus):
    result = (1,)
    for x in roots:
        result = multiply(result, (-residue(x, modulus), 1), modulus)
    return result


def series(x, op, p):
    # Direct rational truncation with extra terms, reducing only at the end.
    return sum(Fraction((p*p*x)**j, p*p*(factorial(j) if op == "exp" else j*(-1)**(j-1)))
               for j in range(1, DIGITS+5))


def check_split():
    count = 0
    for p in PRIMES:
        mod = p**DIGITS
        samples = ((), (0,), (2,), (p, 1, p), (-p, 0, p*p), (1, -1))
        for a in samples:
            pa = poly(a, mod)
            for op in ("log", "exp"):
                expected = poly((series(x, op, p) for x in a), mod)
                assert combine(op, (pa,), p, DIGITS) == expected
                count += 1
            guard = poly(a, mod*p**len(a))
            assert filter_roots("inv", guard, p, DIGITS) == poly(
                (Fraction(1, x) for x in a if x % p), mod)
            assert filter_roots("div", guard, p, DIGITS) == poly(
                (x//p for x in a if x % p == 0), mod)
            count += 2
            for b in samples:
                inputs = (pa, poly(b, mod))
                for op, fn in (("+", int.__add__), ("-", int.__sub__), ("*", int.__mul__)):
                    assert combine(op, inputs, p, DIGITS) == poly(
                        (fn(x, y) for x, y in product(a, b)), mod)
                    count += 1
                expected = (1,)
                for x, y in product(a, b):
                    expected = multiply(expected, (x, y, 1), mod)
                assert combine("root", inputs, p, DIGITS) == expected
                count += 1
    print(f"{count} split multiset comparisons passed.")


def check_ramification():
    for p in PRIMES:
        mod = p**DIGITS
        # Inputs ±sqrt(p) are integral but neither units nor divisible by p.
        f = (-p, 0, 1)
        assert filter_roots("inv", f, p, DIGITS) == (1,)
        assert filter_roots("div", f, p, DIGITS) == (1,)
        assert filter_roots("div", (-p**3, 0, 1), p, DIGITS) == (-p % mod, 0, 1)
        assert not hits(f, 0, p, 1)  # f(0) = 0 mod p alone would be insufficient.
        assert hits((-p**3, 0, 1), 0, p, 1)
        assert not hits((-p**3, 0, 1), 0, p, 2)
        assert combine("+", (f, f), p, DIGITS) == (0, 0, -4*p % mod, 0, 1)
        # Coefficient of T^0 is ±sqrt(p), so the product is T^6-p.
        assert combine("root", (f, (0, 1), (0, 1)), p, DIGITS) == (-p % mod, 0, 0, 0, 0, 0, 1)
        for op, inverse in (("log", "exp"), ("exp", "log")):
            transformed = combine(op, (f,), p, DIGITS)
            assert combine(inverse, (transformed,), p, DIGITS) == (-p % mod, 0, 1)
    print("Ramified roots, repeated outputs and analytic inverses passed at 2, 3, 5, 7.")


def check_balls():
    count = 0
    for p in PRIMES:
        for n in range(1, 4):
            for roots in ((0,), (p, p), (2, -7, p*p), (-1, 1, p, 0)):
                f = poly(roots, p**(n*len(roots)+1))
                for c in range(p**n):
                    assert hits(f, c, p, n) == any((x-c) % p**n == 0 for x in roots)
                    count += 1
        for n in (1, 2, 3):
            # The root has distance p^(-n) even with multiplicity 3.
            assert hits(poly((p**n,)*3, p**(3*n+1)), 0, p, n)
    print(f"{count} split-root ball comparisons and precision boundaries passed.")


def check_tables():
    assert [branch_bound(s) for s in range(1, 8)] == [1, 1, 2, 3, 4, 6, 9]
    for p in PRIMES:
        small = list(expression_tables(p, 3, 4))
        large = list(expression_tables(p, 5, 5))
        for i, entries in enumerate(small, start=1):
            m = p**((3+4-i)*branch_bound(4)+1)
            projected = {tuple(v % m for v in f) for f in large[i-1]}
            assert set(entries) == projected
        assert match(1, p, 6, 1) == (1, "1")
        assert match(0, p, 6, 1) == (1, "0")
        assert match(-1, p, 6, 3)[0] == 3
        # The two normalized analytic terms have the same first digit at odd p.
        for op in ("exp", "log"):
            y = residue(series(1, op, p), p**DIGITS)
            assert match(y, p, DIGITS, 2)[0] == 2
        for inputs in ((), ((-1, 1),)):
            try:
                combine("root", inputs, p, 2)
            except ValueError:
                continue
            raise AssertionError("invalid root arity accepted")
    # This integer is elementary, despite the lower bound at six digits.
    assert match(137, 5, 6, 5) is None
    # Agreement with a short program at one precision does not persist in general.
    assert match(1+5**6, 5, 6, 1) and match(1+5**6, 5, 7, 1) is None
    print("Nested precision tables, node counts and false equality controls passed.")


def check_centered():
    # Subtracting a constant creates a different series, solely for testing.
    for p, box, d in ((7, (1, 1, 1), 1), (11, (1, 1, 18), 2)):
        g = level_series(*box, p, 20)
        g[0] -= evaluate(g, (p+1)**2, p**20)
        law = prepare(g, p, 20)
        assert law.precision >= 6 and len(law.polynomial) == d+1
        assert all(match(c, p, 6, 5) is None for c in law.polynomial[:-1])
        assert match(law.polynomial[-1], p, 6, 1)[0] == 1
    print("Centered controls at 7 and 11 excluded all terms through five nodes at six digits.")


if __name__ == "__main__":
    check_split()
    check_ramification()
    check_balls()
    check_tables()
    check_centered()
