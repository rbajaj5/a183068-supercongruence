"""Exact valuations for a prime dilation of a MacMahon box.

Run with five integers a b c p r. All finite computations use integers.
See related-results/RectangularBoxValuations.md for the proof and complexity.
"""
from argparse import ArgumentParser
from decimal import Decimal
from functools import lru_cache
from math import comb, inf, isqrt
from typing import NamedTuple


class Valuations(NamedTuple):
    count: int
    quotient_minus_one: int | float
    difference: int | float


def _split(n, p):
    """Return the valuation and unit part of a positive integer."""
    if n <= 0:
        raise ValueError("expected a positive integer")
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v, n


def _hyper_order(n, p):
    """Order of product(t ** (n - t) for t in range(1, n))."""
    total, d = 0, p
    while d < n:
        h = (n - 1) // d
        total += h * n - d * h * (h + 1) // 2
        d *= p
    return total


def initial_order(a, b, c, p):
    return (sum(_hyper_order(n, p) for n in (a, b, c, a + b + c))
            - sum(_hyper_order(n, p) for n in (a + b, a + c, b + c)))


@lru_cache(maxsize=128)
def harmonic_square(p):
    """H_2 mod p^3. Accumulate fractions using one final modular inverse."""
    modulus = p**3
    numerator, denominator = 0, 1
    for t in range(1, p):
        square = t * t
        numerator = (numerator * square + denominator) % modulus
        denominator = denominator * square % modulus
    return numerator * pow(denominator, -1, modulus) % modulus


def moment(x, y, z, k):
    """T_k by Newton differences, independent of the number of cells."""
    values = [(i + z + 1)**(2*k) - (i + 1)**(2*k) for i in range(2*k)]
    total = 0
    for j in range(2, 2*k + 2):
        total += values[0] * (comb(x + y, j) - comb(x, j) - comb(y, j))
        values = [b - a for a, b in zip(values, values[1:])]
    return total


@lru_cache(maxsize=256)
def _weight(p, k, digits):
    """S_k mod p^digits, also with only one modular inverse."""
    modulus = p**digits
    numerator, denominator = 0, 1
    for t in range(1, p):
        power = pow(t, 2*k, modulus)
        numerator = (numerator * power + (p - t) * denominator) % modulus
        denominator = denominator * power % modulus
    return numerator * pow(denominator, -1, modulus) % modulus


def normalized_log(x, y, z, p, digits):
    """log(U)/L modulo p^digits. The inputs are the pre-dilation sides."""
    if digits < 1:
        raise ValueError("precision must be positive")
    size = x * y * z * (x + y + z)
    v_size, size_unit = _split(size, p)
    modulus = p**digits
    total = 0
    for k in range(1, digits + 1):
        vk, ku = _split(k, p)
        # Bound before multiplying by S_k. No division by a nonunit mod p^m.
        if 2*k - vk - v_size >= digits:
            continue
        num = p**(2*k) * moment(x, y, z, k)
        scaled, rem = divmod(num, p**(vk + v_size))
        if rem:
            raise ArithmeticError("moment denominator bound failed")
        if scaled % modulus:
            total -= scaled * _weight(p, k, digits) * pow(ku * size_unit, -1, modulus)
    return total % modulus


def _digit_count(n, p):
    digits = 0
    while n:
        n //= p
        digits += 1
    return digits


def moment_order(x, y, z, p):
    """Exact v_p(log(U)/L) by a finite precision search for any prime."""
    # After dilation there are at most (p*z + 1)^(p^2*x*y) arrays.
    limit = p**2 * x * y * _digit_count(p*z + 1, p)
    digits = min(4, limit)
    while True:
        residue = normalized_log(x, y, z, p, digits)
        if residue:
            return _split(residue, p)[0]
        if digits == limit:
            raise ArithmeticError("nonvanishing bound failed")
        digits = min(2 * digits, limit)


def _normalized_order(a, b, c, p, r):
    if p == 2:
        return 2
    if p == 3:
        return 4
    h2 = harmonic_square(p)
    if h2 % (p*p):
        return 4
    if h2:
        return 5
    scale = p**(r - 1)
    return moment_order(scale*a, scale*b, scale*c, p)


def box_valuations(a: int, b: int, c: int, p: int, r: int) -> Valuations:
    """Return v_p(P_r), v_p(U_r-1), v_p(P_r-P_{r-1}^p) in that order."""
    if any(type(n) is not int for n in (a, b, c, p, r)):
        raise TypeError("all five inputs must be integers")
    if min(a, b, c) < 0 or r < 1:
        raise ValueError("use nonnegative sides and a positive level")
    if p < 2 or any(p % d == 0 for d in range(2, isqrt(p) + 1)):
        raise ValueError("p must be prime")
    if min(a, b, c) == 0:
        return Valuations(0, inf, inf)
    initial = initial_order(a, b, c, p)
    count = p**r * initial if initial else 0
    shape = _split(a * b * c * (a + b + c), p)[0]
    quotient = 4*(r - 1) + shape + _normalized_order(a, b, c, p, r)
    return Valuations(count, quotient, quotient + count)


def _decimal_integer(text):
    # Accept only ordinary signed integers. Decimal's exact integer conversion
    # works beyond the interpreter's default decimal string length limit.
    digits = text[1:] if text.startswith(("+", "-")) else text
    if not digits.isdecimal():
        raise ValueError("expected a decimal integer")
    return int(Decimal(text))


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("a", "b", "c", "p", "r"):
        parser.add_argument(name, type=_decimal_integer)
    args = parser.parse_args()
    try:
        result = box_valuations(**vars(args))
    except (ValueError, TypeError) as exc:
        parser.error(str(exc))
    print("v_p(P_r) =", Decimal(result.count))
    print("v_p(U_r - 1) =", Decimal(result.quotient_minus_one))
    print("v_p(P_r - P_{r-1}^p) =", Decimal(result.difference))


if __name__ == "__main__":
    main()
