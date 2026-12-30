"""Exact perturbations of polynomial controls for the rectangular box level law.

These are synthetic inputs, not box series. Python 3.10+, standard library.
All polynomials have coefficients in ascending order.
"""
from fractions import Fraction
from itertools import zip_longest
from math import inf

from rectangular_box_levels import prepare
from rectangular_box_valuations import _split


def order(x, p):
    if not x:
        return inf
    return _split(abs(x.numerator), p)[0] - _split(x.denominator, p)[0]


def value(poly, x):
    result = 0
    for c in reversed(poly):
        result = result * x + c
    return result


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def divide(poly, monic):
    """Exact quotient and remainder by a monic polynomial."""
    assert monic[-1] == 1
    rem = list(poly)
    quotient = [0] * (len(poly) - len(monic) + 1)
    for i in reversed(range(len(quotient))):
        quotient[i] = rem.pop()
        for j, c in enumerate(monic[:-1]):
            rem[i+j] -= c * quotient[i]
    return quotient, rem


def perturb(p, mu, unit, q, index, nodes, delta):
    """Return Q', C and V' for V'Q' = VQ + p^(-mu) L C, L = prod(T-s)."""
    if not 0 <= index < len(q)-1 or not q[0]:
        raise ValueError("require a lower coefficient and nonzero Q(0)")
    new = list(q)
    new[index] += delta
    if not new[0]:
        raise ValueError("the zero multiplicity changed")
    c = divide([0]*index + [p**mu * delta * x for x in unit], new)[1]
    factor = [1]
    for s in nodes:
        # (T-s) B = Q' - Q'(s), so -B/Q'(s) inverts T-s modulo Q'.
        b, (den,) = divide(new, [-s, 1])
        if not den or not value(q, s):
            raise ValueError("a sample is a root")
        inverse = [-Fraction(x, den) for x in b]
        c = divide(multiply(c, inverse), new)[1]
        factor = multiply(factor, [-s, 1])
    changed = [x + Fraction(y, p**mu) for x, y in zip_longest(
        multiply(unit, q), multiply(factor, c), fillvalue=0)]
    new_unit, rem = divide(changed, new)
    assert not any(rem)
    return new, c, new_unit


def residues(poly, modulus):
    return tuple(c.numerator * pow(c.denominator, -1, modulus) % modulus for c in poly)


def check_case(p, mu, m, unit, q, index, jet, samples, digits):
    nodes = (0,)*jet + samples
    # The determinant of multiplication by L modulo Q has valuation
    # sum_s v_p(Q(s)), including repeated factors at zero.
    loss = sum(order(value(q, s), p) for s in nodes)
    # Beyond 2s > v_p(Q(0)) the constant term wins at every p^(2s).
    tail = order(q[0], p)
    bound = max([tail] + [order(value(q, p**(2*s)), p) for s in range(tail//2+1)])
    assert loss < inf and bound < inf
    depth = loss + max(digits, bound+1)
    delta = (-p)**depth
    new, c, new_unit = perturb(p, mu, unit, q, index, nodes, delta)
    assert min(order(x, p) for x in c) >= mu + depth - loss
    assert all(order(value(new, s), p) == order(value(q, s), p) for s in nodes)

    def recover(v, polynomial):
        assert order(v[0], p) == 0 and all(order(x, p) >= 1 for x in v[1:])
        w = [0]*m + polynomial
        g = [p**mu * x for x in multiply(v, w)]
        # Use one more digit than the perturbation depth to see the change.
        law = prepare(residues(g, p**(mu+depth+1)), p, mu+depth+1)
        assert law.content == mu and law.polynomial == residues(w, p**(depth+1))
        assert law.unit == residues(v, p**(depth+1))
        return g, w

    g, w = recover(unit, q)
    changed, new_w = recover(new_unit, new)
    expected = [0] * len(w)
    expected[m+index] = delta
    assert [y-x for x, y in zip(w, new_w)] == expected
    diff = [y-x for x, y in zip_longest(g, changed, fillvalue=0)]
    assert any(diff) and not any(diff[:m+jet])
    assert min(order(x, p) for x in diff) >= mu + digits
    assert all(value(changed, s) == value(g, s) for s in samples)
    for s in range(40):
        point = p**(2*s)
        observed = order(value(g, point), p)
        assert observed == order(value(changed, point), p)
        if 2*s > tail:
            assert observed == mu + 2*s*m + tail
    return loss


def controls(p):
    # Fail if there is no lower coefficient, a sample hits either root,
    # or the proposed constant coefficient changes the zero multiplicity.
    for q, nodes, delta in (([1], (), p), ([-1, 1], (1,), p),
                            ([-1-p, 1], (1,), p), ([-p, 1], (), p)):
        try:
            perturb(p, 0, [1], q, 0, nodes, delta)
        except ValueError:
            continue
        raise AssertionError("invalid perturbation accepted")
    # A shift by p^2 is too shallow for L=T^3 and Q=T+p.
    _, c, _ = perturb(p, 0, [1], [p, 1], 0, (0, 0, 0), p**2)
    assert order(c[0], p) == -1
    # Even a shift invisible modulo p^4 can change the order at T=p^2.
    q = [-p**2-p**5, 1]
    new, _, _ = perturb(p, 0, [1], q, 0, (), p**4 * (1+p))
    assert (order(value(q, p**2), p), order(value(new, p**2), p)) == (5, 4)


def main():
    total = nonunit = 0
    for p in (2, 3, 5, 7):
        controls(p)
        a = Fraction(1, p+1)
        v = [p-1, p*a, 0, -p**2*a]
        repeated = [-p**2-p**5, 1]
        # Include a repeated unit root, vanishing intermediate coefficients
        # and a repeated nonunit root close to the sample p^2.
        cases = (
            (0, 0, [1, p], [a, 1]),
            (2, 1, [1+p, 0, -p], multiply([1, 1], [1, 1])),
            (3, 0, v, [1, 0, 0, 1]),
            (1, 2, v, multiply(multiply(repeated, repeated), [p*a, 1])),
        )
        for mu, m, unit, q in cases:
            for jet, samples, digits in ((0, (), 1), (2, (1, p**2), 7),
                                         (6, (a, 1, p**2, p**6), 17)):
                for index in range(len(q)-1):
                    loss = check_case(p, mu, m, unit, q, index, jet, samples, digits)
                    nonunit += loss > 0
                    total += 1
    print(f"{total} exact perturbations passed, {nonunit} with nonunit determinants.")
    print(f"{2*total} preparations, {40*total} level orders and 24 negative controls passed.")


if __name__ == "__main__":
    main()
