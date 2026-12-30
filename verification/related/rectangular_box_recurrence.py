"""Fixed-box coefficients from the exact shift of F'(t)/t, without box counts.

Use small inputs. Work includes all unit residues below p*(x+y+z).
The optional expression test is exhaustive only through its node limit.
"""
from argparse import ArgumentParser
from collections import Counter
from decimal import Decimal
from math import isqrt, prod

from rectangular_box_expressions import expression_tables
from rectangular_box_valuations import _decimal_integer, _split


def weights(x, y, z):
    result = Counter((x, y, z, x+y+z))
    result.subtract((x+y, y+z, z+x))
    return {k: s for k, s in result.items() if s}


def numerator_series(box, p, digits):
    """Compute A(t)=F'(t)/t modulo p^digits by signed falling powers."""
    if p < 5 or digits < 1:
        raise ValueError("requires p >= 5 and positive precision")
    modulus = p**digits
    # i+1-v_p(i) >= (i+1)/2, so later terms vanish.
    length = 2*digits
    coeff = [0]*(length+1)
    for k, sign in weights(*box).items():
        step = p*k
        # Cancel the p-part of i in the numerator before reducing.
        scale = [0]
        for i in range(1, length+1):
            e, unit = _split(i, p)
            power = pow(step, i+1, modulus*p**e) // p**e
            scale.append((-1)**(i-1)*sign*power*pow(unit, -1, modulus) % modulus)
        for a in range(1, step):
            if a % p == 0:
                continue
            inv = 1
            for i in range(1, length+1):
                inv = inv*pow(a+(i-1)*step, -1, modulus) % modulus
                coeff[i] = (coeff[i] + inv*scale[i]) % modulus
    result = [0]*(length+1)
    falling = [1]
    for i in range(1, length+1):
        falling = [(a-(i-1)*b) % modulus for a, b in zip([0]+falling, falling+[0])]
        for j, value in enumerate(falling):
            result[j] = (result[j]+coeff[i]*value) % modulus
    return result


def series(box, p, digits):
    """All coefficients of G modulo p^digits, padded with zeros."""
    if digits < 1:
        raise ValueError("positive precision required")
    factor = prod(box)*sum(box)
    v, _ = _split(factor, p)
    length = 2*(digits+v)
    guard = 0
    while p**(guard+1) <= length+2:
        guard += 1
    a = numerator_series(box, p, digits+v+guard)
    g = []
    modulus = p**digits
    for i in range(2, length+1, 2):
        e, unit = _split(factor*(i+2), p)
        q, r = divmod(a[i], p**e)
        if r:
            raise ArithmeticError("nonintegral normalized coefficient")
        g.append(q*pow(unit, -1, modulus) % modulus)
    return g


def moments(h, d, p, n):
    """Negative Laurent coefficients of T H'/H, by a geometric sum."""
    if not d:
        return []
    mod = p**n
    unit = pow(h[d], -1, mod)
    tail = {i-d: a*unit % mod for i, a in enumerate(h) if i != d and a % mod}
    width = max([0, *tail])
    term = {i: i*a % mod for i, a in tail.items()}
    sums = [0]*d
    for _ in range((n-1)*(width+1)+d):
        if not term:
            break
        for j in range(1, d+1):
            sums[j-1] = (sums[j-1]+term.get(-j, 0)) % mod
        nxt = {}
        for i, a in term.items():
            for j, b in tail.items():
                nxt[i+j] = (nxt.get(i+j, 0)-a*b) % mod
        term = {i: a for i, a in nxt.items() if a}
    return sums


def extract(g, p, digits):
    """Return content and ascending W mod p^(digits-content), or None."""
    g = [a % p**digits for a in g]
    if not any(g):
        return None
    mu = min(_split(a, p)[0] for a in g if a)
    h = [a//p**mu for a in g]
    d = max(i for i, a in enumerate(h) if a % p)
    if d >= p:
        raise ValueError("Newton division requires degree below p")
    n = digits-mu
    sums = moments(h, d, p, n)
    mod = p**n
    w = [1]
    for k in range(1, d+1):
        w.append(-sum(s*t for s, t in zip(sums, reversed(w)))*pow(k, -1, mod) % mod)
    return mu, tuple(reversed(w))


def recurrence_law(box, p, n):
    """Compute mu and W mod p^n for the p-primitive box."""
    if p < 2 or any(p % i == 0 for i in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")
    if len(box) != 3 or min(*box, n) < 1:
        raise ValueError("use three positive sides and positive precision")
    if p in (2, 3):
        return (2 if p == 2 else 4), (1,)
    common = min(_split(k, p)[0] for k in box)
    primitive = tuple(k//p**common for k in box)
    digits = 6
    while True:
        law = extract(series(primitive, p, digits), p, digits)
        if law is not None:
            mu, w = law
            if len(w) == 1 or digits >= mu+n:
                return mu, tuple(c % p**n for c in w)
            digits = mu+n
        else:
            digits *= 2


def residual(poly, w, p, n):
    """Return min(n, v_p(P(w))). A return of n only means inconclusive."""
    value = 0
    modulus = p**n
    for a in reversed(poly):
        value = (value*w + a) % modulus
    return _split(value, p)[0] if value else n


def survivor(w, p, n, size):
    """First representative with P(w)=0 mod p^n, or None."""
    for table in expression_tables(p, n, size):
        for poly, name in table.items():
            if residual(poly, w, p, n) == n:
                return name
    return None


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("box", nargs=3, type=_decimal_integer)
    parser.add_argument("p", type=int)
    parser.add_argument("digits", type=int)
    parser.add_argument("--test", nargs=2, type=int, metavar=("INDEX", "SIZE"))
    args = parser.parse_args()
    try:
        mu, w = recurrence_law(args.box, args.p, args.digits)
        if args.test is not None:
            j, size = args.test
            if not 0 <= j < len(w) or size <= 0:
                raise ValueError("use an index from 0 through deg W and positive size")
            name = survivor(w[j], args.p, args.digits, size)
    except ValueError as exc:
        parser.error(str(exc))
    print("Content exponent =", mu)
    print("W ascending modulo p^digits =", " ".join(str(Decimal(a)) for a in w))
    if args.test is not None:
        if name is None:
            print("All expressions through the requested size are excluded.")
        else:
            print("First surviving polynomial comes from", name)
            print("Survival alone certifies neither a matching branch nor equality.")


if __name__ == "__main__":
    main()
