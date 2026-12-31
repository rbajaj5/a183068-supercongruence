"""Exact small-support checks for recovery from one harmonic lag.

Run python3 lag_recovery.py with assertions enabled. Only the standard
library and lag_counts.xz are used. All covariances are in count units.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import isqrt
from pathlib import Path
import lzma
import struct

N = 250_000


@lru_cache(None)
def coordinates(p):
    assert p % 4 == 1 and p > 1
    assert all(p % j for j in range(3, isqrt(p) + 1, 2))
    for b in range(1, isqrt(p) + 1):
        a = isqrt(p - b*b)
        if a*a + b*b == p:
            return a, b
    raise ValueError('No split representation')


def real_power(p, d):
    """Real part of (a+ib)^(4d) for the forward calculation."""
    a, b = coordinates(p)
    x, y = 1, 0
    for _ in range(4*d):
        x, y = a*x - b*y, b*x + a*y
    return x


def trace(p, d):
    """Twice the real part, independently computed by a trace recurrence."""
    a, b = coordinates(p)
    t = 2*p*p - 16*a*a*b*b
    x, y = 2, t
    for _ in range(d):
        x, y = y, t*y - p**4*x
    assert x % p
    return x


def covariance(s, t, lag):
    d = abs(lag)
    for r, h in (s, t):
        assert r >= 0 and all(v > 0 for v in h.values())
        assert r + sum(h.values()) <= N
    r, h = s
    u, k = t
    return Q((-1)**d * r*u) + sum(
        Q(h[p]*k[p]*real_power(p, d), 2*p**(2*d)) for p in h.keys() & k.keys()
    )


def support(den):
    """Small examples only. In the model, den has only split prime divisors."""
    p = 5
    while den > 1:
        if den % p == 0:
            yield p
            while den % p == 0:
                den //= p
        p += 4
        assert p <= den or den == 1


def residue(value, p, d):
    modulus = p**(2*d)
    scaled = value*modulus
    return scaled.numerator * pow(scaled.denominator*trace(p, d), -1, modulus) % modulus


def recover(c, lag, self_pair=False):
    """Decode overlaps, or the counts themselves for a self pair.

    Inputs are a single exact covariance, the lag, and whether it is a
    self pair. Neither the prime support nor the original rows are supplied.
    """
    d = abs(lag)
    if d < (7 if self_pair else 8):
        raise ValueError('Outside the uniform recovery range')
    four = 4*Q(c)
    primes = set(support(four.denominator))
    ambiguous = self_pair and d == 7
    if ambiguous:
        primes.discard(5)  # a multiple of 5^14 can disappear entirely
    w = {p: residue(four, p, d) for p in primes}
    assert all(0 < v <= N*N < p**(2*d) for p, v in w.items())
    remainder = four - sum(Q(v*trace(p, d), p**(2*d)) for p, v in w.items())
    lifts = range(residue(four, 5, d), N*N + 1, 5**14) if ambiguous else (0,)
    solutions = []
    for v in lifts:
        rest = remainder
        weights = w.copy()
        if v:
            weights[5] = v
            rest -= Q(v*trace(5, d), 5**(2*d))
        rr = (-1)**d * rest / 4
        if rr.denominator != 1 or rr < 0 or rr + sum(weights.values()) > N*N:
            continue
        if not self_pair:
            return int(rr), weights
        r = isqrt(int(rr))
        h = {p: isqrt(z) for p, z in weights.items()}
        if r*r == rr and all(h[p]**2 == z for p, z in weights.items()):
            if r + sum(h.values()) <= N:
                solutions.append((r, h))
    assert len(solutions) == 1
    return solutions[0]


def boundaries():
    assert 5**14 <= N*N < 5**16 and N*N < 13**14
    R = real_power(5, 7)
    assert R == 5_583_548_873 == 60_319*92_567
    # Cross pairs at d=7 can cancel completely.
    a, b = (60_319, {5: 156_250}), (92_567, {5: 78_125})
    assert covariance(a, b, 7) == covariance((0, {}), (0, {}), 7) == 0
    # Self pairs at d=6 can have the same exact rational covariance.
    c, e = (23_506, {5: 15_625}), (20_592, {5: 46_875})
    assert real_power(5, 6) == 32_125_393
    assert covariance(c, c, 6) == covariance(e, e, 6) == Q(1_137_189_465, 2)
    # For self pairs at d=7 only the 5-weight could differ. Orient h'>h.
    # h'^2-h^2 = m*5^14, 2(r'^2-r^2) = m*R.
    # Both differences must be differences of squares modulo 4.
    diff = {(i*i - j*j) % 4 for i in range(4) for j in range(4)}
    assert diff == {0, 1, 3} and N*N // 5**14 == 10
    possible = [m for m in range(1, 11) if m*R % 2 == 0
                and m*5**14 % 4 in diff and m*R//2 % 4 in diff]
    assert possible == [8]
    for m in possible:
        assert isqrt(m*5**14) + isqrt(m*R//2) > N
    print('Exact cross collision at 7 and self collision at 6 verified.')
    print('Self lag 7: only m=8 survives parity, ruled out by total mass.')


def gram_pair():
    """Read just the two small first-block E1 histograms, at 2^(-1/4) and 1."""
    with lzma.open(Path(__file__).with_name('lag_counts.xz'), 'rb') as f:
        assert f.read(8) == b'GRAMLG01'
        n, nnz = struct.unpack('<II', f.read(8))

        def ints(size):
            return struct.unpack(f'<{size}i', f.read(4*size))

        r, a, b, ptr = ints(2310), ints(n), ints(n), ints(2311)
        assert ptr[-1] == nnz
        i, j = 3*385 + 120, 3*385 + 128
        lo, hi = ptr[i], ptr[j+1]
        f.seek(4*lo, 1)
        cols = ints(hi - lo)
        f.seek(4*(nnz - hi + lo), 1)
        hits = ints(hi - lo)

    def row(k):
        h = {a[cols[l]]**2 + b[cols[l]]**2: hits[l]
             for l in range(ptr[k] - lo, ptr[k+1] - lo)}
        return r[k], h
    return row(i), row(j)


def run():
    boundaries()
    s, t = gram_pair()
    assert s == (49_768, {5: 11_325, 13: 8})
    assert t == (54_393, {5: 22_863, 13: 141, 17: 10})
    cross = recover(covariance(s, t, 8), 8)
    assert cross == (49_768*54_393, {5: 11_325*22_863, 13: 8*141})
    print('Gram E1 cross-zoom recovered ramified and split overlaps at 8:', cross)
    rows = [s, t, (0, {}), (N, {}), (0, {5: N}), (20, {5: 78_125}),
            (120, {5: 156_250, 13: 13, 65_537: 800}),
            (2, {5: 234_375, 2_946_901: 45}), (0, {2_946_901: 7})]
    count = 0
    for r, h in rows:
        for lag in (7, -7, 8, -9, 16):
            x = (r, h)
            assert recover(covariance(x, x, lag), lag, True) == x
            count += 1
        for u, k in rows:
            expected = (r*u, {p: h[p]*k[p] for p in h.keys() & k.keys()})
            for lag in (8, -8, 9, -16):
                assert recover(covariance((r, h), (u, k), lag), lag) == expected
                count += 1
    print(count, 'exact single-lag recoveries passed.')


if __name__ == '__main__':
    run()
