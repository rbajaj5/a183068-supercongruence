"""Exact checks for RECTBOX-M4. All calculations use integers or fractions."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import factorial, prod

from rectangular_box_levels import evaluate, level_series

PRIMES = (5, 7, 11)
BOXES = tuple(combinations_with_replacement(range(1, 4), 3))


def terms(x, y, z):
    return ((x, 1), (y, 1), (z, 1), (x+y+z, 1),
            (x+y, -1), (x+z, -1), (y+z, -1))


def factors(p, box):
    for k, sign in terms(*box):
        for m in range(1-p*k, p*k):
            if m % p:
                yield p*k, m, sign*(p*k-abs(m))


def check_factors(p):
    for k in range(1, 10):
        # Split the two linear factors of each lambda term.
        exponents = Counter()
        for j in range(1-k, k):
            for i in range(1, p):
                for m in (p*j-i, p*j+i):
                    exponents[m] += (k-abs(j))*(p-i)
        assert exponents == {m: p*k-abs(m) for m in range(1-p*k, p*k) if m % p}
        assert sum(exponents.values()) == p*(p-1)*k*k


def check_recurrence(p, box, digits=12):
    modulus = p**digits
    coeff = level_series(*box, p, digits)

    def dilation(t):
        return prod(box)*sum(box)*t**4*evaluate(coeff, t*t, modulus) % modulus

    for u, v in ((0, 1), (1, 2), (-4, 3), (3, 1)):
        t = u*pow(v, -1, modulus) % modulus
        d = (dilation(t+1)-2*dilation(t)+dilation(t-1)) % modulus
        assert d % p**2 == 0
        # v_p(d^k/k!) >= k for every k >= 1.
        truncated = sum(Fraction(d**k, factorial(k)) for k in range(digits))
        expected = truncated.numerator*pow(truncated.denominator, -1, modulus)
        actual = prod(pow(a*t+m, e, modulus) for a, m, e in factors(p, box))
        assert (actual-expected) % modulus == 0


def check_complex(p, box):
    # t=(r+is)/d. Compare |Q(t)|^2 with 1, including both endpoints.
    for r, s, d in ((1, 0, 1), (-1, 0, 1), (0, 1, 1),
                    (3, 4, 5), (12, 5, 13), (-7, 2, 5)):
        assert r*r+s*s >= d*d
        powers = [(a*r+m*d, a*s, e) for a, m, e in factors(p, box)]
        assert sum(e for _, _, e in powers) == 0
        numerator = prod((x*x+y*y)**e for x, y, e in powers if e > 0)
        denominator = prod((x*x+y*y)**(-e) for x, y, e in powers if e < 0)
        assert numerator > denominator


def check_half_integers(p):
    count = 0
    for box in combinations_with_replacement((1, 3, 5), 3):
        for r in range(-5, 6, 2):
            order = 0
            for a, m, e in factors(p, box):
                n = abs(a*r+2*m)
                assert n
                order += e*((n & -n).bit_length()-2)  # v_2(n/2)
            assert order < 0
            count += 1
    return count


def check_triples():
    count = 0
    for a, b, c in combinations(range(-5, 6), 3):
        result = Counter()
        for j in range(a+1, c):
            weight = min((c-b)*(j-a), (b-a)*(c-j))
            assert weight > 0
            result[j-1] += weight
            result[j] -= 2*weight
            result[j+1] += weight
        assert result == Counter({a: c-b, b: a-c, c: b-a})
        count += 1
    return count


if __name__ == "__main__":
    halves = 0
    for prime in PRIMES:
        check_factors(prime)
        for sides in BOXES:
            check_recurrence(prime, sides)
            check_complex(prime, sides)
        halves += check_half_integers(prime)
    cases = len(PRIMES)*len(BOXES)
    print(f"{9*len(PRIMES)} factor tables, {4*cases} recurrences, "
          f"{6*cases} complex norms, {halves} half-integers, "
          f"{check_triples()} triple identities passed.")
