"""Minimum expression size for a p-adic prefix, up to a search budget.

Terms and their size are defined in RectangularBoxElementaryValues.md.
The calculator is exhaustive, intended for small budgets (try 4 to 6).
A match certifies proximity to one branch, never equality by itself.
"""
from argparse import ArgumentParser
from itertools import product
from math import comb, isqrt

from rectangular_box_coefficients import box_coefficients
from rectangular_box_expression_ops import combine
from rectangular_box_levels import prepare
from rectangular_box_valuations import _decimal_integer, _split


def branch_bound(size):
    """Product bound from all arities summing to size-1."""
    bounds = [1]
    for edges in range(1, size):
        bounds.append(max(k*bounds[edges-k] for k in range(1, edges+1)))
    return bounds[-1]


def filter_roots(op, poly, p, precision):
    """Keep only integral outputs of inversion or division by p.

    Input must carry at least precision + degree digits.
    """
    if op == "inv":
        f = poly[::-1]
    elif op == "div":
        f = [a*p**i for i, a in enumerate(poly)]
    else:
        raise ValueError("unknown filter")
    law = prepare(f, p, precision+len(poly)-1)
    if law is None or law.precision < precision:
        raise ArithmeticError("insufficient guard digits")
    modulus = p**precision
    return tuple(a % modulus for a in law.polynomial)


def hits(poly, c, p, digits):
    """Does any Cp root belong to c + p^digits O_Cp?

    A monic input of degree d needs d*digits + 1 coefficient digits.
    """
    d = len(poly)-1
    if not d:
        return False
    modulus = p**(d*digits+1)
    c %= p**digits

    def order(i):
        value = sum(comb(j, i)*poly[j]*c**(j-i) for j in range(i, d+1))
        value = value*p**(i*digits) % modulus
        return _split(value, p)[0] if value else d*digits+1

    return order(0) >= min(order(i) for i in range(1, d+1))


def compositions(total, parts):
    if parts == 1:
        yield (total,)
    else:
        for i in range(1, total-parts+2):
            for rest in compositions(total-i, parts-1):
                yield (i, *rest)


def expression_tables(p, digits, size):
    """Generate one {polynomial: representative} table per exact tree size."""
    if min(size, digits) < 1 or p < 2 or any(p % i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("use a prime and positive digit and size bounds")
    bound = branch_bound(size)
    tables = [{}]
    for s in range(1, size+1):
        work = (digits+size-s)*bound+1
        if s == 1:
            table = {(0, 1): "0", (p**work-1, 1): "1"}
        else:
            table = {}
            for poly, name in tables[s-1].items():
                for op in ("inv", "div", "exp", "log"):
                    if op in ("inv", "div"):
                        result = filter_roots(op, poly, p, work)
                    else:
                        result = combine(op, (poly,), p, work)
                    if len(result) > 1:
                        table.setdefault(result, f"{op}({name})")
            for k in range(2, s):
                for sizes in compositions(s-1, k):
                    for children in product(*(tables[i].items() for i in sizes)):
                        polys, names = zip(*children)
                        for op in (("+", "-", "*", "root") if k == 2 else ("root",)):
                            result = combine(op, polys, p, work)
                            table.setdefault(result, f"{op}({','.join(names)})")
        tables.append(table)
        yield table


def match(c, p, digits, size):
    """Return minimum size and one term hitting the target, or None."""
    for s, table in enumerate(expression_tables(p, digits, size), 1):
        for poly, name in table.items():
            if hits(poly, c, p, digits):
                return s, name
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("p", "digits", "size"):
        parser.add_argument(name, type=int)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--box", nargs=4, type=_decimal_integer, metavar=("X", "Y", "Z", "INDEX"))
    mode.add_argument("--residue", type=_decimal_integer, help="test an arbitrary integer prefix")
    args = parser.parse_args()
    try:
        if min(args.digits, args.size) < 1:
            raise ValueError("digits and size must be positive")
        c = args.residue
        if args.box is not None:
            x, y, z, j = args.box
            _, w = box_coefficients(x, y, z, args.p, args.digits)
            if not 0 <= j < len(w):
                raise ValueError("index must be between 0 and deg W inclusive")
            if j == len(w)-1:
                print("Exact leading coefficient 1. Minimum size 1 at every precision.")
                return
            c = w[j]
        result = match(c, args.p, args.digits, args.size)
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    if result is None:
        print(f"Every matching expression needs more than {args.size} nodes.")
    else:
        print("Minimum nodes =", result[0])
        print("A term with a matching branch =", result[1])
        print("exp and log use the normalized operations in the proof.")
        print("The match concerns only the requested digits.")


if __name__ == "__main__":
    main()
