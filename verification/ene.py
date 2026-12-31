"""Exact truncated eñe calculations in the determinant convention.

A series is [1, h1, ..., hN]. A vector of ghosts, cycle counts or local
coordinates is [0, x1, ..., xN]. All output is exact through degree N.
"""

from fractions import Fraction
from math import gcd, lcm


def multiply(left, right):
    """Ordinary multiplication at common precision."""
    if len(left) != len(right):
        raise ValueError("different precisions")
    return [sum(left[j] * right[n-j] for j in range(n+1)) for n in range(len(left))]


def divide(top, bottom):
    """Ordinary series division with denominator of constant term one."""
    if len(top) != len(bottom) or not bottom or bottom[0] != 1:
        raise ValueError("equal precisions and a normalized denominator required")
    out = []
    for n, value in enumerate(top):
        out.append(value - sum(bottom[k] * out[n-k] for k in range(1, n+1)))
    return out


def ghosts(h):
    """-T H'/H, including the zero constant."""
    return divide([-i * x for i, x in enumerate(h)], h)


def from_ghosts(x):
    """Solve -T H' = H g by coefficient recursion in characteristic zero."""
    if not x or x[0] != 0:
        raise ValueError("use a zero placeholder at index 0")
    h = [1]
    for n in range(1, len(x)):
        h.append(-Fraction(sum(x[k] * h[n-k] for k in range(1, n+1)), n))
    return h


def star(h, k):
    return from_ghosts([x*y for x, y in zip(ghosts(h), ghosts(k), strict=True)])


def displacement(h, m):
    """D_m(H) = H(T^m)/H(T)^m, computed without logarithms."""
    if m < 1 or not h or h[0] != 1:
        raise ValueError("positive index and constant term one required")
    top = [0 if i % m else h[i//m] for i in range(len(h))]
    power = [1] + [0] * (len(h)-1)
    while m:
        if m % 2:
            power = multiply(power, h)
        m //= 2
        if m:
            h = multiply(h, h)
    return divide(top, power)


def strip(n, p):
    """Return u and p^r for n=u p^r and prime p."""
    if n < 1 or p < 2:
        raise ValueError("require a positive index and a prime")
    u = n
    while u % p == 0:
        u //= p
    return u, n//u


def coordinates(h, p):
    """Return u [T^n] log(D_p(H))/p for n=u p^r, with p prime."""
    g = ghosts(displacement(h, p))
    return [0] + [Fraction(-strip(n, p)[0] * g[n], p*n) for n in range(1, len(h))]


def cycle_product(b, c):
    """Cycle multiplicities of a Cartesian product, including virtual cycles."""
    if len(b) != len(c) or not b or b[0] or c[0]:
        raise ValueError("equal precisions and index 0 placeholders required")
    out = [0] * len(b)
    for i in range(1, len(b)):
        for j in range(1, len(c)):
            k = lcm(i, j)
            if k < len(out):
                out[k] += gcd(i, j) * b[i] * c[j]
    return out
