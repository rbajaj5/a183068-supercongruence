"""Exact checks for the elementary formula obstruction for rectangular boxes.

These finite tests check algebra used in the proof. They assume no
higher-order Wolstenholme prime and do not test transcendence numerically.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import factorial, gcd, isqrt, prod

from rectangular_box_coefficients import determinant
from rectangular_box_levels import antiderivative, shape


FORMS = tuple(u for u in product((0, 1), repeat=3) if any(u))
SIGNS = tuple((-1)**(sum(u)+1) for u in FORMS)
PRIMES = tuple(p for p in range(5, 102) if all(p % i for i in range(2, isqrt(p)+1)))


def dot(u, v):
    return sum(a*b for a, b in zip(u, v))


def check_forms():
    directions = Counter()
    for u, v in combinations(FORMS, 2):
        w = tuple(u[i]*v[j] - u[j]*v[i] for i, j in ((1, 2), (2, 0), (0, 1)))
        scale = gcd(*w)
        assert scale and dot(u, w) == dot(v, w) == 0
        directions[tuple(sorted(a//scale for a in (*w, -sum(w))))] += 1
    assert directions == {(-1, 0, 0, 1): 18, (-1, -1, 1, 1): 3}

    count = 0
    for k in range(1, 13):
        # Compute B_k(n) from its recurrence, independently of its coefficients.
        values = [sum((n-i)*i**(2*k) for i in range(1, n)) for n in range(46)]
        coeff = antiderivative(k)
        for n, value in enumerate(values):
            assert value == sum(c*n**(2*j) for j, c in enumerate(coeff))
        for box in product(range(1, 4), repeat=3):
            size = prod(box)*sum(box)
            for t in (1, 2, 5):
                lhs = dot(SIGNS, (values[t*dot(u, box)] for u in FORMS))
                rhs = sum(coeff[j+2]*shape(*box, 2*j+4)*t**(2*j) for j in range(k))
                assert lhs == size*t**4*rhs
                count += 1
    print(f"All 21 kernel directions and {count} seven-term identities passed.")


def check_jets():
    regular = singular = 0
    # Differentials of t*(1,y,z) at t=1, y=2, z=3, varying t_y and t_z.
    for a, b in product(range(-6, 7), repeat=2):
        dy = (a, 1+2*a, 3*a)
        dz = (b, 2*b, 1+3*b)
        pairs = [(dot(u, dy), dot(u, dz)) for u in FORMS]
        matrix = [[s*r**(6-i)*t**i for s, (r, t) in zip(SIGNS, pairs)]
                  for i in range(7)]
        brackets = prod(r*v - t*u for (r, t), (u, v) in combinations(pairs, 2))
        assert determinant(matrix) == prod(SIGNS)*brackets
        if brackets:
            regular += 1
        else:
            singular += 1
    assert regular and singular
    print(f"Degree-six determinants passed for {regular} regular and {singular} singular projections.")


def check_poles():
    orbits = cases = 0
    for p in PRIMES:
        poles = [(Fraction(s*i, p), p-i) for i in range(1, p) for s in (-1, 1)]
        totals = Counter()
        for pole, weight in poles:
            totals[pole % 1] += weight
        assert len(totals) == p-1
        for order in range(7):
            factor = (-1)**order*factorial(order)
            assert all(factor*w == factor*p != 0 for w in totals.values())
            orbits += len(totals)
        for k in range(1, 7):
            # Compare the Taylor coefficient of R with 2k*c_k.
            h = sum(Fraction(p, i**(2*k)) - Fraction(1, i**(2*k-1)) for i in range(1, p))
            assert -sum(w/a**(2*k) for a, w in poles) == -2*p**(2*k)*h

        def third(scale, shift):
            # Coefficient of q^(-3) in R(scale*q+shift) from the individual poles.
            return sum(w*(a-shift)**2 for a, w in poles)/scale**3

        A = sum(w for _, w in poles)
        B = third(1, 0)
        assert A == p*(p-1) and B == Fraction(p*p-1, 6)
        rhs = 2*(third(2, 1) + 2*third(2, 0) + third(2, -1))
        lhs = [third(1, u) + third(1, -u) for u in range(p)]
        for a, b in product(range(p), repeat=2):
            delta = lhs[a] + lhs[b] - rhs
            assert delta == 3*B + A*(2*a*a + 2*b*b - Fraction(1, 2))
            assert delta.denominator % p and (2*delta.numerator + delta.denominator) % p == 0
            cases += 1
    print(f"{orbits} pole orbit/order checks and {cases} Laurent coefficient checks passed.")


def quadric(x, y):
    return x*x + y*y + 1 + x*y + x + y


def check_lifts():
    for p in PRIMES:
        x, y = next((a, b) for a, b in product(range(p), repeat=2) if quadric(a, b) % p == 0)
        if (2*x + y + 1) % p == 0:
            x, y = y, x
        inv = pow(2*x + y + 1, -1, p)
        modulus = p
        for _ in range(p-1):
            x += (-(quadric(x, y)//modulus)*inv % p)*modulus
            modulus *= p
            assert quadric(x, y) % modulus == 0
        assert quadric(x or modulus, y or modulus) % p**p == 0
    print(f"Primitive quadric lifts to p^p passed for {len(PRIMES)} primes from 5 to 101.")


if __name__ == "__main__":
    check_forms()
    check_jets()
    check_poles()
    check_lifts()
