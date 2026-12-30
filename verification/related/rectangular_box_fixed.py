"""Sufficient tests for W(t^2) != 0 at a fixed box (RECTBOX-P).

Use positive sides and a nonzero rational t. In the case W = T^m(T-alpha),
an exclusion rules out -t^2 as the coefficient of T^m. This command uses
neither the harmonic shortcut for ordinary primes nor unreviewed hypotheses.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt, lcm


def relations(b, p):
    """Sparse integer rows, with column j representing j/b and e_0 = 0."""
    for j in range(1, b):
        yield Counter((j, b-j))
    for k in range(2, b+1):
        if b % k == 0:
            for s in range(0, b, k):
                row = Counter(s//k + a*(b//k) for a in range(k))
                row[s] -= 1
                row.pop(0, None)
                yield row
    seen = set()
    for j in range(1, b):
        if j in seen:
            continue
        orbit = {}
        while j not in orbit:
            orbit[j] = 1
            j = p*j % b
        seen.update(orbit)
        yield orbit


def in_span(target, rows):
    """Eliminate columns over Q, keeping primitive integer rows."""
    basis = {}

    def reduce_row(source):
        row = {j: v for j, v in source.items() if v}
        while row and (j := min(row)) in basis:
            base = basis[j]
            a, c = base[j], row[j]
            row = {i: a*row.get(i, 0)-c*base.get(i, 0)
                   for i in row.keys() | base.keys()}
            common = gcd(*row.values())
            row = {i: v//common for i, v in row.items() if v}
        return row

    for source in rows:
        row = reduce_row(source)
        if row:
            basis[min(row)] = row
    return not reduce_row(target)


def exclusion(x, y, z, p, t):
    """Return the proof case, or None when no listed test applies."""
    if any(type(a) is not int or a < 1 for a in (x, y, z)):
        raise ValueError("use positive integer sides")
    if type(p) is not int or p < 2 or any(p % j == 0 for j in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")
    if not isinstance(t, (int, Fraction)) or not t:
        raise ValueError("t must be a nonzero rational number")
    if p <= 3:
        return "constant W at 2 or 3"
    if t.denominator % p == 0:
        return "nonintegral p-adic root"
    while x % p == y % p == z % p == 0:
        x, y, z = x//p, y//p, z//p
    signed = [t*s for s in (x, y, z, -x-y-z)]
    integers = [v for v in signed if v.denominator == 1]
    if len(integers) >= 2:
        return "two integer entries"
    if not integers:
        return None

    sign = 1 if integers[0] > 0 else -1
    fracs = [sign*v % 1 for v in signed if v.denominator > 1]
    if sorted(fracs) == sorted(p*u % 1 for u in fracs):
        return "complete orbits"
    b = lcm(*(u.denominator for u in fracs))
    target = Counter(int(b*u)*p % b for u in fracs)
    if in_span(target, relations(b, p)):
        return "gamma relation span"
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("x", "y", "z", "p"):
        parser.add_argument(name, type=int)
    parser.add_argument("t", type=Fraction)
    args = parser.parse_args()
    try:
        reason = exclusion(args.x, args.y, args.z, args.p, args.t)
    except ValueError as exc:
        parser.error(str(exc))
    if reason:
        print(f"Excluded W({args.t**2}) = 0 by {reason}.")
    else:
        print(f"Inconclusive for W({args.t**2}). No root is asserted.")


if __name__ == "__main__":
    main()
