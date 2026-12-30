"""Bounded algebraic candidates for one p-adic box coefficient.

Use small positive degree and naive height bounds. The polynomial search
is exponential in the degree. An empty result excludes the entire bounded
class. A surviving polynomial certifies proximity only.
"""
from argparse import ArgumentParser
from decimal import Decimal
from itertools import pairwise, product
from math import factorial, gcd, isqrt

from rectangular_box_coefficients import box_coefficients
from rectangular_box_valuations import _decimal_integer, _split


def precision(p, degree, height):
    """Least n >= 1 with p**n above the resultant bound."""
    if any(type(x) is not int for x in (p, degree, height)):
        raise TypeError("expected integer prime, degree and height")
    if p < 2 or any(p % i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")
    if min(degree, height) < 1:
        raise ValueError("degree and height bounds must be positive")
    bound = (degree * (degree+1) * height**2)**degree
    n, modulus = 1, p
    while modulus <= bound:
        n += 1
        modulus *= p
    return n


def _value(poly, x):
    result = 0
    for a in reversed(poly):
        result = result*x + a
    return result


def _divisors(n):
    """Positive divisors of a nonzero integer."""
    n = abs(n)
    for i in range(1, isqrt(n)+1):
        if n % i == 0:
            yield i
            if i*i != n:
                yield n//i


def _interpolate(start, values):
    """Integer polynomial on consecutive nodes, or () if nonintegral."""
    result = [0]*len(values)
    basis = [1]
    for j in range(len(values)):
        # In the monic falling-factorial basis, coefficient j is Δ^j/j!.
        coeff, rem = divmod(values[0], factorial(j))
        if rem:
            return ()
        for i, b in enumerate(basis):
            result[i] += coeff*b
        values = [b-a for a, b in pairwise(values)]
        x = start+j
        basis = [a-x*b for a, b in zip([0]+basis, basis+[0])]
    while result and not result[-1]:
        result.pop()
    return tuple(result)


def _divides(poly, factor):
    remainder = list(poly)
    while len(remainder) >= len(factor):
        q, rem = divmod(remainder[-1], factor[-1])
        if rem:
            return False
        for i, a in enumerate(reversed(factor), 1):
            remainder[-i] -= q*a
        remainder.pop()
    return not any(remainder)


def _irreducible(poly):
    """Kronecker test for a primitive, nonconstant integer polynomial."""
    d = len(poly)-1
    if d == 1:
        return True
    # A proper factor of degree <= k takes nonzero divisor values at
    # k+1 successive nodes unless the original polynomial has a root there.
    k = d//2
    start = -(k//2)
    choices = []
    for x in range(start, start+k+1):
        y = _value(poly, x)
        if not y:
            return False
        row = tuple(_divisors(y))
        if choices:  # Choose the sign of the factor at the first node.
            row += tuple(-v for v in row)
        choices.append(row)
    for values in product(*choices):
        factor = _interpolate(start, values)
        if len(factor) > 1 and _divides(poly, factor):
            return False
    return True


def candidate(c, p, degree, height):
    """Find the unique bounded minimal polynomial for a root near c.

    Use the ball c + p**precision(p, degree, height) Z_p. Return None if
    empty of such roots, else the primitive coefficients in ascending
    order with positive leading term. This does not prove equality to c
    or to a coefficient known only by its residue.
    """
    if type(c) is not int:
        raise TypeError("expected an integer residue")
    n = precision(p, degree, height)
    modulus = p**n
    c %= modulus
    for d in range(1, degree+1):
        for leading in range(1, height+1):
            for middle in product(range(-height, height+1), repeat=d-1):
                tail = middle + (leading,)
                value = c * _value(tail, c)
                # Only one possible constant term since modulus > 2*height.
                constant = -value % modulus
                if constant > height:
                    constant -= modulus
                if constant < -height or gcd(constant, *tail) != 1:
                    continue
                derivative = tuple(i*a for i, a in enumerate(tail, 1))
                slope = _value(derivative, c) % modulus
                if not slope:  # v_p(P'(c)) >= n
                    continue
                e = _split(slope, p)[0]
                if (constant + value) % (modulus * p**e):
                    continue
                poly = (constant,) + tail
                if _irreducible(poly):
                    return poly  # The resultant bound rules out a second one.
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("x", "y", "z", "p", "index", "degree", "height"):
        parser.add_argument(name, type=_decimal_integer)
    args = parser.parse_args()
    try:
        n = precision(args.p, args.degree, args.height)
        _, poly = box_coefficients(args.x, args.y, args.z, args.p, n)
        if not 0 <= args.index < len(poly):
            raise ValueError("index must be between 0 and deg W inclusive")
        c = poly[args.index]
    except (TypeError, ValueError) as exc:
        parser.error(str(exc))
    print("base-p digits =", n)
    print("coefficient residue mod p^n =", Decimal(c))
    if args.index == len(poly)-1:
        print("Exact W(T) = 1." if len(poly) == 1 else "Exact leading coefficient = 1.")
        return
    result = candidate(c, args.p, args.degree, args.height)
    if result is None:
        print("Excluded all algebraic values within the degree and height bounds.")
    else:
        print("Candidate minimal polynomial (constant first) =", *map(Decimal, result))
        print("The root matches the residue. Equality remains unproved by this test.")


if __name__ == "__main__":
    main()
