"""Exact tests of the rational shifts and line obstruction in RECTBOX-S2."""

from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations, product
from math import comb, factorial, prod

PRIMES = (5, 7, 11, 13)
CENTERS = (
    (1, 2, 3),
    (5, 1, -2),
    (Fraction(1, 2), Fraction(-1, 3), Fraction(1, 4)),
)


@cache
def residues(p, k):
    """Compute delta_k^2 f' from the first difference of f'(u)/u."""
    # For B=f'/u and r=Delta B, use
    # (u+k) sum_{j=0}^{k-1} r(u+j) - (u-k) sum_{j=-k}^{-1} r(u+j).
    poles = {}
    for j in range(-k, k):
        for i in range(1, p):
            pole = Fraction(-i, p)-j
            assert pole not in poles
            poles[pole] = p*(k+pole if j >= 0 else k-pole)
    return poles


def check_step(p, k):
    """Check the entire triangular sum and the four Laurent coefficients."""
    triangular = Counter()
    for j in range(1-k, k):
        for i in range(1, p):
            for sign in (-1, 1):
                triangular[Fraction(sign*i, p)-j] += (p-i)*(k-abs(j))
    poles = residues(p, k)
    assert poles == triangular
    a = p*(p-1)
    b = Fraction(p*p-1, 6)
    moments = [sum(w*u**r for u, w in poles.items()) for r in range(4)]
    assert moments == [k*k*a, 0, k*k*(b+Fraction(a*(k*k-1), 6)), 0]


@cache
def expansion(p, k, offset, slope):
    """First three Laurent coefficients directly from the shifted poles."""
    poles = residues(p, k)
    return tuple(sum(w*((u-offset)/slope)**j for u, w in poles.items())
                 for j in range(3))


def centered(coeffs, order, h):
    """Apply one difference by expanding (q+h)^(-m) and (q-h)^(-m)."""
    a, b, c = coeffs
    return (2*comb(order+1, 2)*h**2*a,
            2*comb(order+2, 2)*h**2*b,
            2*comb(order+3, 2)*h**2*c + 2*comb(order+3, 4)*h**4*a)


def check_line(p, center, b, c):
    x, y, z = center
    assert x*y*z*(x+y+z)
    direction = (0, b, c)
    rows = []
    for size in (1, 2, 3):
        for indices in combinations(range(3), size):
            n = sum(direction[i] for i in indices)
            if n:
                a = sum(center[i] for i in indices)
                k = 1 + len(rows) % 2
                while Fraction(k, n).denominator % p == 0:
                    k *= p
                rows.append(((-1)**(size+1), a, n, k, Fraction(k, n)))

    if b == 0:
        case, value = 'b=0', 2*x*y
    elif c == 0:
        case, value = 'c=0', 2*x*z
    elif b+c == 0:
        case, value = 'b+c=0', -2*x*(x+y+z)
    else:
        case, value = 'general', -x*x
    assert sum(s for s, *_ in rows) == 0
    assert sum(s*n*n for s, a, n, k, h in rows) == 0
    assert sum(s*a*n for s, a, n, k, h in rows) == 0
    assert sum(s*a*a for s, a, n, k, h in rows) == value != 0

    # Evaluate (5) without applying any inverse formal differential operator.
    total = [0, 0, 0]
    for i, (sign, a, n, k, _) in enumerate(rows):
        coeffs = expansion(p, k, a, n)
        order = 1
        for j, row in enumerate(rows):
            if j != i:
                coeffs = centered(coeffs, order, row[-1])
                order += 2
        total = [u+sign*v for u, v in zip(total, coeffs)]
    factor = factorial(2*len(rows))//2 * prod(row[-1]**2 for row in rows)
    assert total == [0, 0, factor*p*(p-1)*value]
    return case


def main():
    counts = Counter()
    steps = boundary = 0
    for p in PRIMES:
        for k in range(1, 2*p+1):
            check_step(p, k)
            steps += 1
        for center in CENTERS:
            for b, c in product(range(-5, 6), repeat=2):
                if b or c:
                    counts[check_line(p, center, b, c)] += 1
            # On y=0 the differentiated identity would imply R(u+X)=R(u).
            x = center[0]
            shifted = expansion(p, 1, x, 1)
            unshifted = expansion(p, 1, 0, 1)
            assert shifted[1]-unshifted[1] == -p*(p-1)*x != 0
            boundary += 1
    assert len(counts) == 4
    print(f"{steps} rational shift tests and {boundary} boundary tests passed.")
    print(f"{sum(counts.values())} line tests passed in four cases", dict(counts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    main()
