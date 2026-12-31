"""Exact small examples for the lagged eñe product, with no external data.

Run python3 test_lag_factors.py. All complex numbers are pairs of rationals.
The tensor product explicitly loops over pairs of eigenvalues, including
those at distinct primes. It never tests prime labels for equality.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import unittest


ONE = (Q(1), Q(0))
MINUS = (-ONE[0], ONE[1])
POINTS = {5: (2, 1), 13: (3, 2), 17: (4, 1), 29: (5, 2), 37: (6, 1)}
# Twice the integer real part of pi_p^4, separately tabulated.
TRACE1 = {5: -14, 13: -238, 17: 322, 29: 82, 37: 2162}
LAGS = tuple(range(-16, 17)) + (-257, -127, -37, 37, 127, 257)
# Axis, ramified, and split counts. A negative count denotes a contrast.
SELECTED = (323, 49768, {5: 11325, 13: 8})
ROWS = (
    (0, 0, {}),
    (9, 0, {}),
    (4, 7, {}),
    (0, 0, {5: 1}),
    (0, 0, {13: 1}),
    (3, 2, {5: 4, 13: 1, 17: 5}),
    (2, 1, {13: 6, 17: 2, 29: 1}),
    (-2, -3, {5: -2, 29: 3, 37: -1}),
    SELECTED,
)


def mul(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


@lru_cache(None)
def power(z, k):
    # The input is on the unit circle. Inversion is complex conjugation.
    if k < 0:
        return power((z[0], -z[1]), -k)
    w = ONE
    while k:
        if k & 1:
            w = mul(w, z)
        z = mul(z, z)
        k //= 2
    return w


def factors(row, full):
    # Center by discarding the constant axis. Each conjugate pair gives
    # twice the real character. Both copies coincide at the ramified prime.
    _, r, h = row
    if full and r:
        yield MINUS, 2*r
    for p, count in h.items():
        a, b = POINTS[p]
        assert a*a + b*b == p
        x, y = mul(mul((a, b), (a, b)), mul((a, b), (a, b)))
        z = (Q(x, p*p), Q(y, p*p))
        yield z, count
        yield (z[0], -z[1]), count


def tensor(left, right, lag):
    for (z, n), (w, m) in product(left, right):
        yield mul(z, w), power(w, lag), n*m


def projected_ghost(pairs):
    x = y = Q(0)
    for tag, (a, b), mult in pairs:
        if tag == ONE:
            x += mult*a
            y += mult*b
    return x, y


@lru_cache(None)
def cosine(p, n):
    # Integer recurrence, independent of the Gaussian arithmetic above.
    if n == 0:
        return Q(1)
    x, y = 2, TRACE1[p]
    for _ in range(1, n):
        x, y = y, TRACE1[p]*y - p**4*x
    return Q(y, 2*p**(2*n))


def covariance(s, t, lag, full):
    _, r, h = s
    _, r2, h2 = t
    value = Q((-1 if lag % 2 else 1)*r*r2 if full else 0)
    return value + sum(Q(h[p]*h2[p], 2)*cosine(p, abs(lag))
                       for p in h.keys() & h2.keys())


class LagFactors(unittest.TestCase):
    def test_lagged_products(self):
        for s, t, lag, full in product(ROWS, ROWS, LAGS, (False, True)):
            pairs = tensor(factors(s, full), factors(t, full), lag)
            self.assertEqual(projected_ghost(pairs),
                             (4*covariance(s, t, lag, full), 0),
                             (s, t, lag, full))

    def test_before_projection(self):
        # Recover the full oscillatory product before averaging. This detects
        # a reversed twist even when the projected covariance is even in lag.
        def series(row, k):
            axis, r, h = row
            raw = axis + (-r if k % 2 else r)
            raw += sum(n*cosine(p, abs(k)) for p, n in h.items())
            return raw - axis

        for s, t, lag, k in product(ROWS, ROWS, (-5, -1, 0, 1, 4), (1, 3, 7)):
            x = y = Q(0)
            for tag, twist, n in tensor(factors(s, True), factors(t, True), lag):
                a, b = mul(power(tag, k), twist)
                x += a*n
                y += b*n
            self.assertEqual((x, y), (4*series(s, k)*series(t, k+lag), 0))

    def test_selected_zoom(self):
        entries = list(factors(SELECTED, False))
        self.assertEqual(projected_ghost(tensor(entries, entries, 0)),
                         (256511378, 0))
        self.assertEqual(covariance(SELECTED, SELECTED, 1, True),
                         -49768**2 - Q(7*11325**2, 50) - Q(119*8**2, 338))

    def test_specializing_before_projection_fails(self):
        # At p=5 and k=1, lag=1 the plain product at indices 1 and 2
        # has order zero at T=1, but the split lag covariance is -7/50.
        entries = list(factors((0, 0, {5: 1}), False))
        pairs = list(tensor(entries, entries, 1))
        order = sum(n for tag, twist, n in pairs if mul(tag, twist) == ONE)
        self.assertEqual(order, 0)
        self.assertEqual(projected_ghost(pairs), (Q(-14, 25), 0))


if __name__ == '__main__':
    unittest.main()
