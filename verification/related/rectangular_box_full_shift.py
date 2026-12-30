"""Recover the prime and primitive sides from the complete MacMahon pole table.

Use small inputs. The demonstration constructs all poles, discards the original
parameters and runs the inverse on exact rational data alone.
"""
from argparse import ArgumentParser
from collections import Counter
from fractions import Fraction
from math import gcd, isqrt

from rectangular_box_recurrence import weights


def check_prime(p):
    if type(p) is not int or p < 5 or any(p % i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("a prime >= 5 is required")


def pole_table(p, box):
    """Map each actual pole of (1) to its signed residue after normalization."""
    check_prime(p)
    if len(box) != 3 or any(type(x) is not int or x <= 0 for x in box):
        raise ValueError("three positive integer sides are required")
    while all(x % p == 0 for x in box):
        box = tuple(x//p for x in box)
    result = Counter()
    for k, b in weights(*box).items():
        for a in range(1, p*k):
            if a % p:
                result[Fraction(-a, p*k)] += p*k*b
    return {q: r for q, r in result.items() if r}


def invert_residues(p, residues):
    """Recover b by (4). The keys are reduced denominators, not poles."""
    size = max(residues)//p
    mu = [0, 1] + [0]*(size-1)
    for h in range(1, size+1):
        for j in range(2*h, size+1, h):
            mu[j] -= mu[h]
    b = {}
    for k in range(1, size+1):
        value = sum(mu[h]*residues.get(p*k*h, 0)
                    for h in range(1, size//k+1) if h % p)
        weight, rem = divmod(value, p*k)
        if rem:
            raise ValueError("nonintegral signed multiplicity")
        if weight:
            b[k] = weight
    return b


def recover_sides(b):
    """Divide 1-sum b[k] X^k by its three successive binomials."""
    poly = [1]+[-b.get(i, 0) for i in range(1, max(b, default=0)+1)]
    sides = []
    for _ in range(3):
        k = next((i for i in range(1, len(poly)) if poly[i]), None)
        if k is None or poly[k] >= 0:
            raise ValueError("expected another positive side")
        sides.append(k)
        # Accumulate coefficients of poly/(1-X^k) through the original degree.
        for j in range(k, len(poly)):
            poly[j] += poly[j-k]
        if any(poly[-k:]):
            raise ValueError("inexact binomial division")
        del poly[-k:]
    if poly != [1]:
        raise ValueError("expected exactly three factors")
    return tuple(sides)


def recover(table, *, polynomial=()):
    """Recognize an exact partial fraction decomposition and return (p, box).

    Map each Fraction pole to its residue or a tuple of principal coefficients
    in increasing pole order. Supply any polynomial part in ascending order.
    Zero residues must be omitted. No prime or side bound is supplied.
    """
    if any(polynomial) or not table:
        raise ValueError("expected a nonzero proper rational function")
    actual = {}
    residues = {}
    for q, part in table.items():
        if not isinstance(q, Fraction) or not -1 < q < 0:
            raise ValueError("poles must be exact fractions strictly between -1 and 0")
        if isinstance(part, tuple):
            if not part or any(part[1:]):
                raise ValueError("only simple poles are permitted")
            part = part[0]
        if type(part) not in (int, Fraction) or not part or part.denominator != 1:
            raise ValueError("expected nonzero integer residues")
        d = q.denominator
        actual[q] = int(part)
        if residues.setdefault(d, int(part)) != part:
            raise ValueError("inconsistent residues at one denominator")
    # A full denominator contributes phi(d) >= sqrt(d/2) distinct poles.
    if max(residues) > 2*len(actual)**2:
        raise ValueError("incomplete pole table")
    p = gcd(*residues)
    check_prime(p)
    box = recover_sides(invert_residues(p, residues))
    if all(x % p == 0 for x in box) or pole_table(p, box) != actual:
        raise ValueError("table differs from the reconstructed primitive box")
    return p, box


def read_table():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("p", type=int)
    parser.add_argument("box", nargs=3, type=int)
    args = parser.parse_args()
    try:
        return pole_table(args.p, args.box)
    except ValueError as exc:
        parser.error(str(exc))


def main():
    table = read_table()
    p, box = recover(table)
    print("Distinct poles =", len(table))
    print("Recovered prime =", p)
    print("Primitive sides =", *box)


if __name__ == "__main__":
    main()
