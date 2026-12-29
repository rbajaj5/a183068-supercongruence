"""Check the 3-adic congruence and exact valuations for rectangular boxes."""

from __future__ import annotations

from functools import cache
from itertools import combinations_with_replacement
from math import isqrt, prod


MAX_SIDE, LEVELS = 18, 5
DIRECT_SIDE, DIRECT_LEVELS = 12, 3
MODULUS = 3**60


def v3(n: int) -> int:
    if n == 0:
        raise ValueError("zero or insufficient 3-adic precision")
    exponent = 0
    # Direct counts can have many factors of 3.
    while n % 3**18 == 0:
        n //= 3**18
        exponent += 18
    while n % 3 == 0:
        n //= 3
        exponent += 1
    return exponent


def hyperfactorial_table(limit: int) -> tuple[list[int], list[int]]:
    """Track v3(H(n)) and its unit part modulo 3^60 for H(n) = prod_{j<n} j!."""
    orders, units = [0], [1]
    order, unit = 0, 1  # factorial of n - 1 at the start of each iteration
    for n in range(1, limit + 1):
        orders.append(orders[-1] + order)
        units.append(units[-1] * unit % MODULUS)
        e = v3(n)
        order += e
        unit = unit * (n // 3**e) % MODULUS
    return orders, units


def box_parts(
    a: int, b: int, c: int, orders: list[int], units: list[int]
) -> tuple[int, int]:
    numerator = (a, b, c, a + b + c)
    denominator = (a + b, b + c, a + c)
    order = sum(orders[i] for i in numerator) - sum(orders[i] for i in denominator)
    top = prod(units[i] for i in numerator)
    bottom = prod(units[i] for i in denominator)
    return order, top * pow(bottom, -1, MODULUS) % MODULUS


@cache
def hyperfactorial_order(n: int, p: int) -> int:
    """Each multiple t of p^j in H(n) contributes n - t at that level."""
    order, q = 0, p
    while q < n:
        m = (n - 1) // q
        order += m * n - q * m * (m + 1) // 2
        q *= p
    return order


@cache
def primes_below(limit: int) -> tuple[int, ...]:
    return tuple(
        p for p in range(2, limit)
        if all(p % d for d in range(2, isqrt(p) + 1))
    )


def exact_box(a: int, b: int, c: int) -> int:
    """Build the full integer from prime powers, avoiding large divisions."""
    result = 1
    for p in primes_below(a + b + c):
        top = sum(hyperfactorial_order(n, p) for n in (a, b, c, a + b + c))
        bottom = sum(hyperfactorial_order(n, p) for n in (a + b, b + c, c + a))
        assert top >= bottom, (a, b, c, p)
        result *= p ** (top - bottom)
    return result


def main() -> None:
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    examples = {
        (1, 1, 1): (2, 980, 5, 5),
        (1, 1, 2): (3, 41580, 4, 7),
        (1, 1, 3): (4, 572572, 5, 5),
        (1, 3, 4): (35, 217233856319480, 5, 5),
    }
    table = hyperfactorial_table(3 * MAX_SIDE * 3**LEVELS)
    modular = direct = 0
    for a, b, c in combinations_with_replacement(range(1, MAX_SIDE + 1), 3):
        start = exact_box(a, b, c)
        initial_order = v3(start)
        previous_order, previous_unit = box_parts(a, b, c, *table)
        assert previous_order == initial_order
        assert previous_unit == start // 3**initial_order % MODULUS
        previous = start
        shape_order = v3(a * b * c * (a + b + c))
        for r in range(1, LEVELS + 1):
            case = (a, b, c, r)
            scale = 3**r
            sides = (scale * a, scale * b, scale * c)
            order, unit = box_parts(*sides, *table)
            assert order == 3 * previous_order == scale * initial_order, case

            # The powers of 3 cancel in the quotient, even for nonunit counts.
            ratio_order = v3((unit * pow(previous_unit, -3, MODULUS) - 1) % MODULUS)
            diff_order = order + v3((unit - previous_unit**3) % MODULUS)
            assert ratio_order == 4 * r + shape_order, case
            assert diff_order == 4 * r + shape_order + scale * initial_order, case
            assert diff_order >= 4 * r + 1, case
            modular += 1

            if c <= DIRECT_SIDE and r <= DIRECT_LEVELS:
                current = exact_box(*sides)
                actual = v3(current - previous**3)
                assert actual == diff_order, case
                assert actual - 3 * v3(previous) == ratio_order, case
                if r == 1 and (a, b, c) in examples:
                    assert (start, current, ratio_order, actual) == examples[a, b, c]
                previous = current
                direct += 1
            previous_order, previous_unit = order, unit

    assert (modular, direct) == (5700, 1092)
    print("rectangular-box checks at 3 passed")
    print(f"3-adic checks: {modular}")
    print(f"direct integer checks within that range: {direct}")


if __name__ == "__main__":
    main()
