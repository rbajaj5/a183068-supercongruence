"""Exact checks for HyperdeterminantFourierSupercongruence.md."""

from itertools import combinations, product


def hyperdeterminant(values: tuple[int, ...], p: int) -> int:
    a, b, c, d, e, f, g, h = values
    return (
        a * a * h * h
        + b * b * g * g
        + c * c * f * f
        + e * e * d * d
        - 2
        * (
            a * b * g * h
            + a * c * f * h
            + a * e * d * h
            + b * c * f * g
            + b * e * d * g
            + c * e * d * f
        )
        + 4 * (a * d * f * g + b * c * e * h)
    ) % p


def is_square(value: int, p: int) -> bool:
    assert value % p
    return pow(value, (p - 1) // 2, p) == 1


def zero_fiber(q: int) -> int:
    return q**7 + q**4 - q**3


def square_fiber(q: int) -> int:
    return q**3 * (q - 1) * (q + 1) ** 3


def nonsquare_fiber(q: int) -> int:
    return q**3 * (q - 1) ** 3 * (q + 1)


def epsilon_minus_one(q: int) -> int:
    return 1 if q % 4 == 1 else -1


def paired_product(q: int) -> int:
    return q**8 * (1 - 4 * epsilon_minus_one(q) * q * (q * q - 1) ** 2)


def valuation(number: int, p: int) -> int:
    assert number
    answer = 0
    while number % p == 0:
        answer += 1
        number //= p
    return answer


def expected_counts(p: int) -> list[int]:
    expected = [zero_fiber(p)]
    expected.extend(
        square_fiber(p) if is_square(value, p) else nonsquare_fiber(p)
        for value in range(1, p)
    )
    return expected


def plane_counts(p: int) -> list[int]:
    """Recover every fiber from the exterior square, for an odd prime p."""
    assert p > 2 and p % 2
    squares = {x * x % p for x in range(1, p)}
    zero = square = nonsquare = 0
    # One row-reduced basis for each plane in F_p^4.
    for i, j in combinations(range(4), 2):
        free = [k for k in range(i + 1, 4) if k != j]
        free += [4 + k for k in range(j + 1, 4)]
        rows = [0] * 8
        rows[i] = rows[4 + j] = 1
        for digits in product(range(p), repeat=len(free)):
            for k, digit in zip(free, digits):
                rows[k] = digit
            a, b, c, d, e, f, g, h = rows
            m12, m14 = a * f - b * e, a * h - d * e
            m23, m34 = b * g - c * f, c * h - d * g
            delta = ((m14 - m23) ** 2 - 4 * m12 * m34) % p
            if not delta:
                zero += 1
            elif delta in squares:
                square += 1
            else:
                nonsquare += 1
    assert zero + square + nonsquare == (p*p + 1) * (p*p + p + 1)
    sl = p * (p*p - 1)
    dependent = 1 + (p**4 - 1) * (p + 1)
    return [dependent + zero * (p - 1) * sl] + [
        2 * sl * (square if t in squares else nonsquare) for t in range(1, p)
    ]


def exhaustive_prime_field(p: int) -> None:
    counts = [0] * p
    for values in product(range(p), repeat=8):
        counts[hyperdeterminant(values, p)] += 1

    assert counts == plane_counts(p) == expected_counts(p)
    assert sum(counts) == p**8


def main() -> None:
    exhaustive_primes = (3, 5, 7)
    for p in exhaustive_primes:
        exhaustive_prime_field(p)

    larger_primes = (11, 13, 17, 19, 23, 29, 31)
    for p in larger_primes:
        counts = plane_counts(p)
        assert counts == expected_counts(p)
        assert sum(counts) == p**8

    fiber_cases = 0
    valuation_cases = 0
    for p in (3, 5, 7, 11, 13, 17, 19):
        for r in range(1, 7):
            q = p**r
            nonzero_total = (q - 1) // 2 * (
                square_fiber(q) + nonsquare_fiber(q)
            )
            assert zero_fiber(q) + nonzero_total == q**8
            fiber_cases += 1
            if r >= 2:
                difference = paired_product(p**r) - paired_product(p ** (r - 1))
                assert valuation(difference, p) == 8 * (r - 1)
                valuation_cases += 1

    print(
        "PASS:",
        len(exhaustive_primes),
        "exhaustive fields;",
        len(larger_primes),
        "additional exterior-square fields;",
        fiber_cases,
        "symbolic fiber cases;",
        valuation_cases,
        "exact valuation cases.",
    )


if __name__ == "__main__":
    main()
