"""Finite controls for RECTBOX-S3b through S5. Use Python 3.10+ with assertions."""

from fractions import Fraction
from itertools import pairwise, product
from math import comb, isqrt

from rectangular_box_expressions import expression_tables


def multiply(f, g, limit):
    result = [0] * (limit + 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g[:limit + 1 - i]):
            result[i + j] += x * y
    return result


def trees(limit=48):
    # forests[r][s] counts ordered forests of r trees on s nodes, with
    # one mark for each possible algebraic branch, even on invalid inputs.
    forests = [[0] * (limit + 1) for _ in range(limit + 1)]
    forests[0][0] = 1
    phi = [2, 4, 5] + list(range(3, limit + 1))
    power = [1]
    tests = 0
    for n in range(1, limit + 1):
        forests[1][n] = sum(phi[k] * forests[k][n - 1] for k in range(n))
        power = multiply(power, phi, limit)
        for r in range(1, n + 1):
            if r > 1:
                forests[r][n] = sum(
                    forests[1][j] * forests[r - 1][n - j] for j in range(1, n)
                )
            # Independent check by Lagrange inversion.
            assert n * forests[r][n] == r * power[n - r]
            assert 5**r * sum(forests[r][:n + 1]) <= 2**r * 12**n
            tests += 1
    a = Fraction(2, 5)
    assert (2 + 4*a + 3*a*a + a/(1-a)**2 - a)/12 == Fraction(539, 1350) < a
    for p in (2, 3, 5, 7):
        tables = list(expression_tables(p, digits=4, size=5))
        assert len(tables) == 5
        for n, table in enumerate(tables, 1):
            assert sum(len(f) - 1 for f in table) <= forests[1][n]
    print(f"{tests} weighted forest checks through size {limit}, 20 output tables.")


def remainder(f, divisor):
    """Low coefficient first. Divide over the integers by a monic polynomial."""
    assert divisor[-1] == 1
    work = list(f)
    while len(work) >= len(divisor):
        term = work[-1]
        for i, a in enumerate(reversed(divisor), 1):
            work[-i] -= term*a
        assert work.pop() == 0
    return work


def factors():
    # Fiber parameters can include repeated and nonsplit factors.
    count = 0
    for d in ([2, 0, 1], [1, 2, 1], [-2, 1], [3, -1, 0, 1]):
        for f in product(range(-2, 3), repeat=3):
            w = multiply(d, [*f, 1], len(d) + 2)
            assert w[-1] == 1 and not any(remainder(w, d))
            for j in range(len(d)-1):
                w[j] += 1
                assert remainder(w, d) == [int(i == j) for i in range(len(d)-1)]
                w[j] -= 1
            count += 1
    print(f"{count} monic divisibility controls, including repeated factors.")


def shape(n):
    # Extract [X] in the seven forms at (X,b,1), then divide by b(b+1).
    numerator = [0] + [n*comb(n-1, j) for j in range(1, n-1)]
    q = []
    for x in numerator[1:-1]:
        q.append(x - (q[-1] if q else 0))
    assert multiply(q, [0, 1, 1], n - 2) == numerator
    return q


def directions():
    assert shape(6) == [30, 30, 30]
    assert shape(8) == [56, 112, 168, 112, 56]
    count = 0
    for p in range(11, 200):
        if any(p % k == 0 for k in range(2, isqrt(p) + 1)):
            continue
        for n in (6, 8):
            q = shape(n)
            zeros = 0
            for b, c in [(1, u) for u in range(p)] + [(0, 1)]:
                value = sum(x*b**i*c**(n-4-i) for i, x in enumerate(q)) % p
                if b*c*(b+c) % p:
                    numerator = (b+c)**(n-1) - b**(n-1) - c**(n-1)
                    assert (value*b*c*(b+c) - n*numerator) % p == 0
                else:
                    assert value == n*(n-1) % p
                zeros += value == 0
                count += 1
            assert zeros == (2 if p % 3 == 1 else 0)
    print(f"{count} projective direction checks for degrees 1 and 2.")


def normalized_coefficients():
    # Synthetic degree-two path Y=1+u+p*u^3, Z=0. In the reduction,
    # h=1 although deg Y=3. Build the product V W modulo p^(e+1).
    count = 0
    for p, e, extra, v1, u in product(
        (11, 17, 23), range(1, 5), (0, 1), (1, -3), range(25)
    ):
        y = 1 + u + p*u**3
        a = 56*y**4
        if a % p == 0:
            continue
        modulus = p**(e + 1)
        v0 = a + p*(u+2)
        a0, a1 = 12*p**(e+extra), 30*y*y*p**e
        inverse = pow(v0, -1, modulus)
        w0 = a0 * inverse % modulus
        w1 = (a1 - p*v1*w0) * inverse % modulus
        assert w0 % p**e == w1 % p**e == 0
        assert (w1//p**e * a - 30*(1+u)**2) % p == 0
        assert (w0//p**e * a - 12*p**extra) % p == 0
        count += 1
    print(f"{count} normalized nonunit checks on synthetic paths with degree loss.")


def symmetric(squares):
    values = [1]
    for x in squares:
        values.append(0)
        for j in range(len(values) - 1, 0, -1):
            values[j] += x * values[j - 1]
    return values


def rank_controls():
    # Evaluate rational affine forms on a line where no moving slope vanishes.
    # Compare polynomial degrees by forward differences, including duplicates.
    count = 0
    for s, fixed in product(range(1, 7), range(5)):
        for slopes in ([2]*s, [(-1)**i*(i+1) for i in range(s)]):
            constants = symmetric([(i+1)**2 for i in range(fixed)])
            top = symmetric([b*b for b in slopes])
            rows = []
            for t in range(2*s + 2):
                moving = [(b*t+i%2)**2 for i, b in enumerate(slopes)]
                rows.append(symmetric(moving + [(i+1)**2 for i in range(fixed)]))
            for k in range(1, s + fixed + 1):
                j = min(k, s)
                delta = [row[k] for row in rows]
                for i in range(1, 2*j+1):
                    assert all((b-a) % i == 0 for a, b in pairwise(delta))
                    delta = [(b-a)//i for a, b in pairwise(delta)]
                assert set(delta) == {top[j] * constants[k-j]}
                assert delta[0] > 0
                count += 1
    print(f"{count} symmetric coefficient controls with repeated and fixed roots.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    trees()
    factors()
    directions()
    normalized_coefficients()
    rank_controls()
    print("Finite checks only. No arithmetic independence or fixed-box growth inferred.")
