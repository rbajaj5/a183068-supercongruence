"""Evaluate the rectangular box level law. Python 3.10+, standard library.

Inputs: a b c p r [r ...]. Polynomial coefficients are in ascending order.
See related-results/RectangularBoxLevelLaw.md for the proof and precision rules.
"""
from argparse import ArgumentParser
from decimal import Decimal
from fractions import Fraction
from functools import lru_cache
from math import comb, inf, isqrt
from typing import NamedTuple

from rectangular_box_valuations import (
    Valuations, _decimal_integer, _split, _weight, harmonic_square, initial_order,
)


def shape(x, y, z, n):
    """A_n for positive integer representatives, including nonunit sides."""
    num = ((x+y+z)**n - (x+y)**n - (x+z)**n - (y+z)**n + x**n + y**n + z**n)
    result, rem = divmod(num, x*y*z*(x+y+z))
    if rem:
        raise ArithmeticError("nonintegral shape polynomial")
    return result


@lru_cache(maxsize=128)
def antiderivative(k):
    """Coefficients of q^(2i) in the even second antidifference B_k."""
    coeff = [Fraction(0)] * (k + 2)
    for i in range(k + 1, 0, -1):
        residual = Fraction(int(i == k + 1))
        for j in range(i + 1, k + 2):
            residual -= 2 * comb(2*j, 2*i - 2) * coeff[j]
        coeff[i] = residual / (2*i*(2*i - 1))
    return tuple(coeff)


def level_series(x, y, z, p, digits):
    """G(T) modulo p^digits, including every coefficient that can survive."""
    if digits < 1:
        raise ValueError("positive precision required")
    modulus = p**digits
    shapes = [shape(x, y, z, 2*j + 4) for j in range(digits)]
    g = [0] * digits
    for k in range(1, digits + 1):
        b = antiderivative(k)
        # After scaling, the shape times each coefficient is p-integral
        # before multiplying by S_k. Reduce only after exact cancellation.
        factor = Fraction(-p**(2*k), k)
        weight = _weight(p, k, digits)
        for j in range(k):
            c = factor * shapes[j] * b[j + 2]
            unit = c.numerator * pow(c.denominator, -1, modulus)
            g[j] = (g[j] + unit * weight) % modulus
    return g


def evaluate(poly, point, modulus):
    value = 0
    for c in reversed(poly):
        value = (value * point + c) % modulus
    return value


class Prepared(NamedTuple):
    content: int
    polynomial: tuple[int, ...]
    unit: tuple[int, ...]
    precision: int  # digits after removing content

    def order(self, point, p):
        residue = evaluate(self.polynomial, point, p**self.precision)
        if not residue:
            return None  # More digits needed. No claim of an exact zero.
        return self.content + _split(residue, p)[0]


def prepare(coefficients, p, digits):
    """Lift G = p^mu V W. Return None if all the available digits vanish."""
    f = [c % p**digits for c in coefficients]
    if not any(f):
        return None
    mu = min(_split(c, p)[0] for c in f if c)
    f = [c // p**mu for c in f]
    d = max(i for i, c in enumerate(f) if c % p)
    lead = f[d] % p
    inv = pow(lead, -1, p)
    w = [c * inv % p for c in f[:d+1]]
    v = [lead] + [0] * (len(f) - d - 1)
    place = p
    for _ in range(1, digits - mu):
        residual = f.copy()
        for i, a in enumerate(v):
            for j, b in enumerate(w):
                residual[i + j] -= a * b
        if any(c % place for c in residual):
            raise ArithmeticError("lost preparation precision")
        error = [c // place % p for c in residual]
        for i in reversed(range(len(v))):
            q = error[i + d]
            v[i] += place * q
            for j, b in enumerate(w):
                error[i+j] = (error[i+j] - q*b) % p
        for j in range(d):
            w[j] += place * (error[j] * inv % p)
        place *= p
    return Prepared(mu, tuple(w), tuple(v), digits - mu)


def level_valuations(a, b, c, p, levels):
    """Return exact orders for all requested levels, reusing a single W."""
    levels = tuple(levels)
    if any(type(t) is not int for t in (a, b, c, p, *levels)):
        raise TypeError("integer inputs required")
    if min(a, b, c) < 0 or not levels or min(levels) < 1:
        raise ValueError("use nonnegative sides and at least one positive level")
    if p < 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("p must be prime")
    if not a*b*c:
        return [Valuations(0, inf, inf) for _ in levels]

    e = initial_order(a, b, c, p)
    v_shape = _split(a*b*c*(a+b+c), p)[0]
    w = min(_split(n, p)[0] for n in (a, b, c))
    primitive = tuple(n // p**w for n in (a, b, c))
    if p <= 3:
        orders = [2 if p == 2 else 4] * len(levels)
    elif (h2 := harmonic_square(p)):
        orders = [4 if h2 % (p*p) else 5] * len(levels)
    else:
        # For each input level U > 1. Hence W is nonzero at every requested
        # point and all residues become decisive at finite precision.
        digits = 8
        while True:
            law = prepare(level_series(*primitive, p, digits), p, digits)
            if law is not None:
                orders = [law.order(pow(p, 2*(r-1+w), p**law.precision), p)
                          for r in levels]
                if None not in orders:
                    break
            digits *= 2

    results = []
    for r, order in zip(levels, orders):
        count = p**r * e if e else 0
        quotient = 4*(r - 1) + v_shape + order
        results.append(Valuations(count, quotient, count + quotient))
    return results


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("a", "b", "c", "p"):
        parser.add_argument(name, type=_decimal_integer)
    parser.add_argument("levels", type=_decimal_integer, nargs="+")
    args = parser.parse_args()
    try:
        results = level_valuations(**vars(args))
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    print("r   v_p(P_r)   v_p(U_r - 1)   v_p(P_r - P_{r-1}^p)")
    for r, row in zip(args.levels, results):
        print(Decimal(r), *map(Decimal, row), sep="   ")


if __name__ == "__main__":
    main()
