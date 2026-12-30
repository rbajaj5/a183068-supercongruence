"""Independent checks for RectangularBoxValuations.md. Python 3.10+."""
from decimal import Decimal
from itertools import combinations_with_replacement, product
from math import inf
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

from rectangular_box_valuations import (
    box_valuations, harmonic_square, moment, moment_order, normalized_log,
)
from verify_rectangular_fourth_power import DEPTH, exact, hyperfactorials, split


def direct_log(u, size, p, order, precision=8):
    """Compute log(U)/size, allowing v_p(size) extra digits in U."""
    e, unit = split(size, p)
    digits = e + precision
    modulus = p**digits
    # The order is measured directly on the unit quotient. Each term
    # from n=digits onward has order >= 2n - (n-1) >= digits.
    z = (u - 1) % modulus
    assert 2 <= order < digits and z % p**order == 0
    z //= p**order
    total = 0
    for n in range(1, digits):
        v, w = split(n, p)
        shift = n * order - v
        if shift < digits:
            term = p**shift * pow(z, n, modulus) * pow(w, -1, modulus)
            total += term if n % 2 else -term
    assert total % p**e == 0
    return total // p**e * pow(unit, -1, p**precision) % p**precision


def harmonic_formula(x, y, z, p, digits):
    modulus = p**digits
    h2 = sum(pow(t, -2, modulus) for t in range(1, p))
    ans = -3 * p**3 * h2 * pow(2, -1, modulus)
    if digits == 8:
        h4 = sum(pow(t, -4, modulus) for t in range(1, p))
        m = x*x + y*y + z*z + x*y + y*z + z*x
        ans += p**5 * h4 * (6 - 5*m) * pow(4, -1, modulus)
    return ans % modulus


def check_grid():
    modular = integers = logs = harmonic = 0
    for p, depth in DEPTH.items():
        for r in range(1, depth + 1):
            scale = p**(r - 1)
            # D < 2^16 on this grid. Keep at least eight digits after
            # dividing by L = scale^4 D, even if the counts are nonunits.
            modulus = p**(4*r + 24)
            count = hyperfactorials(p, modulus, 36 * p * scale)
            for sides in combinations_with_replacement(range(1, 13), 3):
                a, b, c = sides
                x, y, z = prev = tuple(scale * s for s in sides)
                curr = tuple(p * s for s in prev)
                old_v, old_unit = count(*prev)
                new_v, new_unit = count(*curr)
                assert new_v == p * old_v, (sides, p, r)
                u = new_unit * pow(old_unit, -p, modulus) % modulus
                assert u != 1, (sides, p, r, "insufficient precision")
                measured = split(u - 1, p)[0]
                got = box_valuations(*sides, p, r)
                assert got == (new_v, measured, measured + new_v), (sides, p, r, got)
                modular += 1
                if r <= 2 and c <= 6:
                    size = x * y * z * (x + y + z)
                    actual = direct_log(u, size, p, measured)
                    assert actual == normalized_log(*prev, p, 8), (prev, p, "log")
                    assert moment_order(*prev, p) == split(actual, p)[0]
                    logs += 1
                    if p >= 5:
                        digits = 5 if p == 5 else 6 if p == 7 else 8
                        assert actual % p**digits == harmonic_formula(*prev, p, digits)
                        harmonic += 1
                    if p <= 7:
                        big, small = exact(*curr), exact(*prev)
                        delta = big - small**p
                        assert split(delta, p)[0] == got.difference, (sides, p, r)
                        assert split(big, p)[0] == got.count
                        integers += 1
    assert (modular, integers, logs, harmonic) == (14196, 448, 1232, 1008)
    print(f"{modular:,} modular valuations, including {integers} full integer pairs.")
    print(f"{logs:,} normalized logarithms and finite searches, {harmonic:,} harmonic formulas.")


def check_precision():
    # Force the finite branch on ordinary primes without changing its terms.
    # These cases test the dispatch and do not exhibit a higher-order prime.
    for p, r, sides in product((5, 7, 11, 13), (1, 2, 3), ((1, 1, 1), (1, 3, 4), (5, 7, 9))):
        expected = box_valuations(*sides, p, r)
        with patch("rectangular_box_valuations.harmonic_square", return_value=0):
            assert box_valuations(*sides, p, r) == expected

    # Reconstruct U from full integer counts at higher precision.
    for p, sides in product((2, 3, 5, 7, 11), ((1, 1, 1), (2, 3, 7), (4, 4, 8))):
        x, y, z = sides
        size = x * y * z * (x + y + z)
        precision = 24
        modulus = p**(split(size, p)[0] + precision)
        v, small = split(exact(x, y, z), p)
        w, big = split(exact(p*x, p*y, p*z), p)
        assert w == p*v
        u = big * pow(small, -p, modulus) % modulus
        actual = direct_log(u, size, p, split(u - 1, p)[0], precision)
        assert normalized_log(x, y, z, p, precision) == actual

    cli = Path(__file__).with_name("rectangular_box_valuations.py")
    output = subprocess.check_output(
        [sys.executable, "-B", str(cli), "1", "1", "1", "2", "15000"], text=True
    )
    values = [int(Decimal(line.split(" = ")[1])) for line in output.splitlines()]
    assert values == [2**15000, 59998, 2**15000 + 59998]
    print("36 forced finite searches, 15 checks at 24 digits and large CLI output passed.")


def check_large_primes():
    # Stream H(p), H(2p), H(3p) with H(n) = product of i! for 0 <= i < n.
    # The first lift of the unit cube is H(3p) H(p)^3 / H(2p)^3.
    # We only need residues mod p^6 and a constant number of integers.
    for p, residue in ((16843, 13520), (2124679, 500305)):
        assert harmonic_square(p) == p**2 * residue
        modulus = p**6
        fac = h = 1
        vf = vh = 0
        snapshots = []
        for i in range(1, 3*p + 1):
            h = h * fac % modulus
            vh += vf
            if i % p == 0:
                snapshots.append((vh, h))
                vf += 1  # i <= 3p < p^2
                i //= p
            fac = fac * i % modulus
        (v1, h1), (v2, h2), (v3, h3) = snapshots
        assert v3 + 3*v1 == 3*v2
        big = h3 * pow(h1, 3, modulus) * pow(h2, -3, modulus) % modulus
        diff = (big - pow(2, p, modulus)) % modulus
        assert diff and split(diff, p)[0] == 5
        assert box_valuations(1, 1, 1, p, 1) == (0, 5, 5)
        assert box_valuations(1, 1, p, p, 3) == (0, 14, 14)
        assert moment_order(1, 1, 1, p) == 5
        print(f"p={p}, H_2/p^2 mod p = {residue}, cube difference / p^5 mod p = {diff // p**5}")


def check_boundaries():
    for sides in ((0, 2, 3), (2, 0, 3), (2, 3, 0), (0, 0, 0)):
        assert box_valuations(*sides, 2, 1) == (0, inf, inf)
    for args in ((-1, 2, 3, 2, 1), (1, 2, 3, 6, 1), (1, 2, 3, 2, 0)):
        try:
            box_valuations(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    for x, y, z, k in product(range(1, 6), range(1, 6), range(1, 6), range(1, 11)):
        total = sum((i+j+z+1)**(2*k) - (i+j+1)**(2*k) for i in range(x) for j in range(y))
        assert moment(x, y, z, k) == total
    # Large valuations from a single side, the sum, and common scaling.
    for p in (2, 3, 5, 7, 11):
        t = p**40
        for sides in ((1, 1, t), (1, 2, t - 3), (t, t, t)):
            expected = 2 if p == 2 else 4
            assert moment_order(*sides, p) == expected
    print("Empty and invalid inputs, 1,250 direct moments and 15 large shapes passed.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that checks are enabled.")
    check_boundaries()
    check_grid()
    check_precision()
    check_large_primes()
