"""Elementary content, degree and level polynomial residues for MacMahon boxes.

Inputs are a b c p n, with n the number of base-p digits. All coefficients
are returned in ascending order as integers modulo p**n. See the proof in
related-results/RectangularBoxCoefficients.md.
"""
from argparse import ArgumentParser
from decimal import Decimal
from math import isqrt, prod
from typing import NamedTuple

from rectangular_box_valuations import _decimal_integer, _split, harmonic_square
from verify_rectangular_fourth_power import hyperfactorials


class Coefficients(NamedTuple):
    mu: int
    polynomial: tuple[int, ...]


def sample_count(p, precision):
    """Sufficient samples for the *unnormalized* series at this precision."""
    return max((precision - 3) // 2, precision - (p - 3)//2 - 3)


def _denominator(i, m):
    return prod(i*i - j*j for j in range(1, m+1) if j != i)


def _loss(i, m, p):
    return _split(abs(_denominator(i, m)), p)[0]


def _samples(box, p, m, digits):
    """b_i to digits + v_p(Lagrange denominator), using factorial units."""
    size = prod(box) * sum(box)
    extra = [_loss(i, m, p) for i in range(1, m+1)]
    factors = [_split(size * i**4, p) for i in range(1, m+1)]
    # Cancel old and new count valuations exactly before taking the ratio.
    needed = max(digits + e + loss for (e, _), loss in zip(factors, extra))
    modulus = p**needed
    count = hyperfactorials(p, modulus, p * m * sum(box))
    values = []
    for i, ((e, unit), loss) in enumerate(zip(factors, extra), 1):
        old_v, old = count(*(i*a for a in box))
        new_v, new = count(*(p*i*a for a in box))
        if new_v != p * old_v:
            raise ArithmeticError("inconsistent count valuations")
        ratio = new * pow(old, -p, modulus) % modulus
        quot, rem = divmod(ratio - 1, p**e)
        if rem:
            raise ArithmeticError("nonintegral sample")
        target = p**(digits + loss)
        values.append(quot * pow(unit, -1, target) % target)
    return values


def interpolate(values, p, digits):
    """Lagrange on i^2. Retain a common p-power denominator until after summing."""
    m = len(values)
    denominators = [_denominator(i, m) for i in range(1, m+1)]
    losses = [_split(abs(den), p)[0] for den in denominators]
    guard = max(losses)
    modulus = p**(digits + guard)
    # Product of the linear factors, ascending order.
    full = [1]
    for i in range(1, m+1):
        full = [(a - i*i*b) % modulus for a, b in zip([0] + full, full + [0])]
    result = [0] * m
    for i, (value, den, loss) in enumerate(zip(values, denominators, losses), 1):
        scale = value * p**(guard-loss) * pow(den // p**loss, -1, modulus) % modulus
        term = 0
        for j in reversed(range(m)):
            term = (full[j+1] + i*i*term) % modulus
            result[j] = (result[j] + scale * term) % modulus
    if any(c % p**guard for c in result):
        raise ArithmeticError("interpolant is not integral at this precision")
    return [c // p**guard for c in result]


def determinant(matrix):
    """Bareiss elimination over the integers, including singular numerators."""
    a = [row.copy() for row in matrix]
    previous = sign = 1
    for i in range(len(a) - 1):
        if not a[i][i]:
            j = next((k for k in range(i+1, len(a)) if a[k][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign *= -1
        pivot = a[i][i]
        for row in a[i+1:]:
            for k in range(i+1, len(a)):
                row[k], rem = divmod(pivot*row[k] - row[i]*a[i][k], previous)
                if rem:
                    raise ArithmeticError("nonexact determinant division")
            row[i] = 0
        previous = pivot
    return sign * a[-1][-1]


def from_polynomial(series, p, mu, d, digits):
    """Apply the determinant formula to B or G known mod p**(mu+digits)."""
    if d == 0:
        return (1,)
    mod = p**digits
    c = (mu - 2)//2 - d
    if c < 1 or any(x % p**mu for x in series):
        raise ValueError("inconsistent degree or content")
    h = [(x // p**mu) % mod for x in series]
    q = c * (digits-1)

    def row(k):
        return [h[k-j] if 0 <= k-j < len(h) else 0 for j in range(q+1)]

    matrix = [row(d+i) for i in range(q+1)]
    inverse = pow(determinant(matrix), -1, mod)
    answer = []
    for index in range(d):
        numerator = determinant([row(index)] + matrix[1:])
        answer.append(numerator * inverse % mod)
    return tuple(answer + [1])


def recover(sample_source, p, digits):
    """sample_source(m, N) must include the interpolation guards for N."""
    k = (p - 3)//2
    first = interpolate(sample_source(k, p), p, p)
    if not any(first):
        raise ArithmeticError("level degree bound failed")
    mu = min(_split(c, p)[0] for c in first if c)
    d = max(j for j, c in enumerate(first) if c % p**(mu+1))
    if not d:
        return Coefficients(mu, (1,))
    n = mu + digits
    m = sample_count(p, n)
    poly = interpolate(sample_source(m, n), p, n)
    return Coefficients(mu, from_polynomial(poly, p, mu, d, digits))


def box_coefficients(a, b, c, p, digits, *, samples=False):
    """Return exact mu and W mod p**digits. Use samples=True for formula (2)."""
    if any(type(v) is not int for v in (a, b, c, p, digits)):
        raise TypeError("expected five integers")
    if min(a, b, c, digits) < 1:
        raise ValueError("positive sides and digit count required")
    if p < 2 or any(p % j == 0 for j in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")
    if p <= 3:
        return Coefficients(2 if p == 2 else 4, (1,))
    if not samples and (h2 := harmonic_square(p)):
        return Coefficients(4 if h2 % p**2 else 5, (1,))
    common = p**min(_split(x, p)[0] for x in (a, b, c))
    box = tuple(x // common for x in (a, b, c))
    if samples:
        return recover(lambda m, n: _samples(box, p, m, n), p, digits)

    # A possible higher-order prime may make K samples prohibitively expensive.
    # The original G has the same growth bound and the same polynomial.
    from rectangular_box_levels import level_series
    accuracy = min(8, p)
    while True:
        g = level_series(*box, p, accuracy)
        if any(g):
            mu = min(_split(v, p)[0] for v in g if v)
            d = max(j for j, v in enumerate(g) if v % p**(mu+1))
            if accuracy >= mu + digits or not d:
                return Coefficients(mu, from_polynomial(g, p, mu, d, digits))
            accuracy = mu + digits
        else:
            if accuracy >= p:
                raise ArithmeticError("level content bound failed")
            accuracy = min(2*accuracy, p)


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("a", "b", "c", "p", "digits"):
        parser.add_argument(name, type=_decimal_integer)
    parser.add_argument("--samples", action="store_true",
                        help="evaluate the box sample formula directly for small inputs")
    args = parser.parse_args()
    try:
        mu, poly = box_coefficients(**vars(args))
    except (ValueError, TypeError) as exc:
        parser.error(str(exc))
    print("mu =", Decimal(mu))
    print("degree =", len(poly)-1)
    print("coefficients (constant first) mod p^n =", *map(Decimal, poly))


if __name__ == "__main__":
    main()
