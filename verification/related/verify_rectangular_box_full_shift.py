"""Exact finite checks of RECTBOX-R1 and R2. Run with assertions enabled."""
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb, factorial, gcd, prod

from rectangular_box_full_shift import invert_residues, pole_table, recover
from rectangular_box_levels import level_series
from rectangular_box_recurrence import numerator_series

PRIMES = (5, 7, 11, 13)
BOXES = tuple(combinations_with_replacement(range(1, 7), 3))
DIGITS = 14


def vector(box):
    """Build 1-product(1-X^side), independently of the signed subset list."""
    poly = [1]
    for k in box:
        poly = [a-b for a, b in zip(poly+[0]*k, [0]*k+poly)]
    return {k: -v for k, v in enumerate(poly) if k and v}


def check_inverse(p, box):
    # Expand (2) at every reduced numerator, including zero residue classes.
    b = vector(box)
    by_d = {}
    expected = {}
    for k in range(1, sum(box)+1):
        d = p*k
        r = sum(p*j*c for j, c in b.items() if j % k == 0 and (j//k) % p)
        if r:
            by_d[d] = r
            for u in range(1, d):
                if gcd(u, d) == 1:
                    expected[Fraction(-u, d)] = r
    assert gcd(*by_d) == p and max(by_d) == p*sum(box)
    assert invert_residues(p, by_d) == b
    assert pole_table(p, box) == expected
    assert recover(expected) == (p, tuple(sorted(box)))
    return len(expected)


def invalid(function, *args, **kwargs):
    try:
        function(*args, **kwargs)
    except ValueError:
        return
    raise AssertionError((function.__name__, args, kwargs))


def check_bad_data():
    p = 7
    for prime in (2, 3, 4, 9, 25, 49):
        invalid(pole_table, prime, (1, 1, 1))
    for box in ((0, 1, 2), (-1, 1, 2), (1, 2), (1, 2, 3, 4)):
        invalid(pole_table, p, box)
    table = pole_table(p, (2, 3, 5))
    d = p*10
    assert table[Fraction(-1, d)] == d
    invalid(recover, {})
    invalid(recover, table, polynomial=(0, 1))
    assert recover({q: (r, 0) for q, r in table.items()}) == (p, (2, 3, 5))
    for q in (Fraction(-1), Fraction(0), Fraction(-4, 3), -0.25):
        invalid(recover, {**table, q: 1})
    for u in (1, 3):
        # Remove a single representative, preserving the other numerators.
        q = Fraction(-u, d)
        assert q in table
        invalid(recover, {x: r for x, r in table.items() if x != q})
        for value in (0, -d, Fraction(1, 2), (d, 1)):
            invalid(recover, {**table, q: value})
    invalid(recover, {x: r for x, r in table.items() if x.denominator != d})
    for multiplier in (-1, 2):
        invalid(recover, {x: multiplier*r for x, r in table.items()})
    for d in (2, 3, 9, 25):
        invalid(recover, {Fraction(-u, d): d for u in range(1, d) if gcd(u, d) == 1})
    # Complete simple tables, but from only one, two or four binomials.
    for box in ((1,), (1, 2), (1, 2, 4, 8)):
        fake = Counter()
        for k, b in vector(box).items():
            for a in range(1, p*k):
                if a % p:
                    fake[Fraction(-a, p*k)] += b*p*k
        invalid(recover, {q: r for q, r in fake.items() if r})


def rank(rows):
    """Sparse elimination over Q, with no reduction modulo a prime."""
    basis = {}
    for row in rows:
        row = row.copy()
        while row:
            i = max(row)
            if i not in basis:
                basis[i] = {j: Fraction(a, row[i]) for j, a in row.items()}
                break
            c = row[i]
            for j, a in basis[i].items():
                row[j] = row.get(j, 0)-c*a
                if not row[j]:
                    del row[j]
    return len(basis)


def log_residues(p, b, shift):
    """Residues of the logarithmic derivative of (6)."""
    result = Counter()
    for k, value in b.items():
        for a in range(1-p*k, p*k):
            if a % p:
                result[Fraction(-a, p*k)-shift] += value*(p*k-abs(a))
    return {q: v for q, v in result.items() if v}


def check_ranks(p):
    boxes = tuple(combinations_with_replacement(range(1, 5), 3))
    vectors = [vector(box) for box in boxes]
    r = rank(vectors)
    assert 1 < r < len(boxes)
    # Principal coefficients of derivatives at each pole order, separated
    # by order and by orbit. The interval (-1,0) labels the orbits.
    derivatives = []
    logs = []
    for box, b in zip(boxes, vectors):
        poles = pole_table(p, box)
        for n in (0, 1, 3):
            derivatives.append({(n+1, q): (-1)**n*factorial(n)*a for q, a in poles.items()})
        for j in (-1, 0, 1):
            logs.append(log_residues(p, b, j))
    assert rank(derivatives) == rank(logs) == 3*r
    # Cancel the total exactly. Test the newly exposed largest index,
    # including interference from adjacent translates of the logarithms.
    x, y = (1, 1, 4), (1, 2, 3)
    b = Counter(vector(x))
    b.subtract(vector(y))
    k = max(i for i, a in b.items() if a)
    assert k < sum(x) == sum(y)
    poles = Counter(pole_table(p, x))
    poles.subtract(pole_table(p, y))
    q = max(q for q, a in poles.items() if a)
    assert q == Fraction(-1, p*k) and poles[q] == p*k*b[k]
    for j in (-3, 0, 2):
        residues = Counter(log_residues(p, vector(x), j))
        residues.subtract(log_residues(p, vector(y), j))
        residues.update(log_residues(p, vector(y), j+1))
        q = max(q for q, a in residues.items() if a)
        assert q == 1-Fraction(1, p*k)-j and residues[q] == b[k]
    return r


def derivative(values):
    return [i*values[i] for i in range(1, len(values))]+[0]


def check_identities(p, box):
    """Compare all coefficients in (7) from three distinct expansions."""
    mod = p**DIGITS
    # F from cell moments, A from falling powers, R from the actual poles.
    f = [0]*4
    for c in level_series(*box, p, DIGITS):
        f.extend((prod(box)*sum(box)*c % mod, 0))
    a = numerator_series(box, p, DIGITS)
    a.extend([0]*(len(f)-len(a)))
    r = [0]*len(f)
    for q, residue in pole_table(p, box).items():
        inv = q.denominator*pow(-q.numerator, -1, mod) % mod
        term = residue*inv
        for i in range(DIGITS):
            r[i] = (r[i]+term) % mod
            term = -inv*term % mod
    # P = F(t+1)-F(t), H = tP-F.
    delta = [sum(comb(i, j)*f[i] for i in range(j+1, len(f))) % mod
             for j in range(len(f))]
    h = [v-w for v, w in zip([0]+delta, f)]
    linear = [u+v for u, v in zip(r, [0]+r)]
    quadratic = [0]+linear[:-1]
    lhs = (derivative(delta), derivative(h), derivative(derivative(h)))
    rhs = ([u+v for u, v in zip(a, linear)],
           [u+v for u, v in zip(delta, quadratic)],
           [u+v+w for u, v, w in zip(a, linear, derivative(quadratic))])
    for j, (left, right) in enumerate(zip(lhs, rhs)):
        assert len(left) == len(right) == len(f)
        assert all((u-v) % mod == 0 for u, v in zip(left, right)), (p, box, j)


def main():
    count = poles = series = 0
    for p in PRIMES:
        assert 5 not in vector((2, 3, 5))  # A single and a pair cancel.
        assert Fraction(-1, p) not in pole_table(p, (1, 1, 1))
        boxes = (*BOXES, (6, 12, 18), (1, p, p*p), (2*p, 3*p, 5), (7, 2, 5))
        for box in boxes:
            if gcd(*box) % p:
                poles += check_inverse(p, box)
                count += 1
        for box in ((1, 1, 1), (2, 3, 5), (6, 12, 18), (1, p, 2*p)):
            table = pole_table(p, tuple(x*p**2 for x in reversed(box)))
            assert table == pole_table(p, box)
            assert recover(table) == (p, box)
        r = check_ranks(p)
        for box in ((1, 1, 1), (2, 3, 5), (1, p, 2*p), (6, 12, 18)):
            check_identities(p, box)
            series += 1
    check_bad_data()
    print(f"{count} inverse checks covering {poles} poles, 16 common-power checks.")
    print("Invalid inputs, incomplete tables and inconsistent residues rejected.")
    print(f"{len(PRIMES)} rank checks ({r} to {3*r}) and extreme-pole tests passed.")
    print(f"{3*series} coefficientwise identities (7) passed modulo p^{DIGITS}.")
    print("Finite checks do not establish algebraic independence or pointwise growth.")


if __name__ == "__main__":
    main()
