"""Folded prime Gram cloud pilot. Run with Python 3, numpy, scipy and mpmath.
Fits only on the first 250,000 Gram indices. No public repository files used.
"""

import mpmath as mp
import numpy as np
from numpy import cos, log, pi, sin, sqrt
from numpy.polynomial import Polynomial
from scipy.special import digamma, lambertw, loggamma


def coefficients():
    """Riemann-Siegel C_0 through C_5 from the derivative formulae in
    https://mathworld.wolfram.com/Riemann-SiegelFormula.html (eqs. 7–12).
    Expand psi(1/2+x) via power series division at high precision, avoiding
    the removable singularities at x=±1/4. Then evaluate in binary64."""
    with mp.workdps(115):
        q = 2 * mp.pi
        den = []
        c = []
        for j in range(48):
            v = -mp.cos(-q * 5 / 16 + mp.pi * j / 2) * q**j / mp.factorial(j)
            den.append((-1) ** j * q ** (2 * j) / mp.factorial(2 * j))
            c.append(v - sum(den[k] * c[j - k] for k in range(1, j + 1)))
    P = Polynomial([float(v) for a in c for v in (a, 0)])
    d = P.deriv
    return [
        P,
        -d(3) / (96 * pi**2),
        d(2) / (64 * pi**2) + d(6) / (18432 * pi**4),
        -d(1) / (64 * pi**2) - d(5) / (3840 * pi**4) - d(9) / (5308416 * pi**6),
        P / (128 * pi**2)
        + 19 * d(4) / (24576 * pi**4)
        + 11 * d(8) / (5898240 * pi**6)
        + d(12) / (2038431744 * pi**8),
        -5 * d(3) / (3072 * pi**4)
        - 901 * d(7) / (82575360 * pi**6)
        - 7 * d(11) / (849346560 * pi**8)
        - d(15) / (978447237120 * pi**10),
    ]


def generate(nmax=750000):
    """Return index, Gram height, Re E1, Im E1, Z and Z' including two guard rows."""
    n = np.arange(nmax + 2)
    a = n + 1 / 8
    t = 2 * pi * a / lambertw(a / np.e).real
    for _ in range(4):
        z = 0.25 + 0.5j * t
        dt = (digamma(z).real - log(pi)) / 2
        t -= (loggamma(z).imag - 0.5 * t * log(pi) - n * pi) / dt
    dt = (digamma(0.25 + 0.5j * t).real - log(pi)) / 2
    q = sqrt(t / (2 * pi))
    m = q.astype(int)
    x = q - m - 0.5
    parity = 1 - 2 * (n % 2)
    sg = parity * (2 * (m % 2) - 1)
    R = np.zeros_like(t)
    Rd = R.copy()
    for j, P in enumerate(coefficients()):
        w = q ** (-0.5 - j)
        C = P(x)
        R += w * C
        Rd += w * (P.deriv()(x) - (0.5 + j) * C / q) / (4 * pi * q)
    Z = sg * R
    Zp = sg * Rd
    E1 = np.zeros(len(n), complex)
    K = np.arange(1, m[-1] + 1)
    primes = np.ones(m[-1] + 1, bool)
    primes[0:2] = False
    for k in K[1:]:
        if primes[k]:
            primes[k * k :: k] = False
    for h in range(0, len(n), 4096):
        S = slice(h, h + 4096)
        k = K[: m[S][-1]]
        mask = (k <= m[S, None]) / sqrt(k)
        ang = t[S, None] * log(k)
        u, v = mask * cos(ang), mask * sin(ang)
        Z[S] += 2 * u.sum(axis=1)
        Zp[S] += 2 * ((dt[S, None] - log(k)) * v).sum(axis=1)
        E1[S] = (u[:, primes[k]] + 1j * v[:, primes[k]]).sum(axis=1)
    return np.column_stack((n, t, E1.real, E1.imag, Z * parity, Zp * parity))


def verify(D):
    n, t, re, im, z, zp = D.T
    inds = np.unique(
        np.r_[
            0,
            1,
            2,
            50,
            125,
            126,
            134,
            195,
            211,
            1000,
            10000,
            100000,
            249999,
            250000,
            250001,
            500000,
            500001,
            750000,
            750001,
            np.argsort(abs(z))[:8],
            np.random.default_rng(20261231).integers(126, len(t), size=16),
        ]
    )
    res = []
    with mp.workdps(30):
        for j in inds:
            g = mp.grampoint(int(j))
            Z = mp.siegelz(g)
            Zd = mp.siegelz(g, derivative=1)
            assert (Z > 0) == (z[j] > 0)
            res.append(
                [
                    int(j),
                    float(abs(t[j] - g)),
                    float(abs(z[j] - Z)),
                    float(abs(zp[j] - Zd)),
                    float(abs(log(abs(zp[j] / z[j])) - mp.log(abs(Zd / Z)))),
                ]
            )
            if abs(z[j]) < 1e-5:
                z[j], zp[j] = float(Z), float(Zd)
    assert set(np.flatnonzero(abs(z) < 1e-5)).issubset(set(inds))
    res = np.array(res)
    np.savetxt(
        "checks.csv",
        res,
        delimiter=",",
        header="n,err_t,err_Z,err_Zprime,err_logmu",
        comments="",
        fmt=["%d"] + ["%.12g"] * 4,
    )
    print(
        "Spot checks n>=126:",
        (res[:, 0] >= 126).sum(),
        "max abs errors t,Z,Zprime,logmu",
        res[res[:, 0] >= 126, 1:].max(axis=0),
    )
    print(
        "First 126 signs positive after parity correction:",
        np.all((1 - 2 * (n[:126] % 2)) * z[:126] > 0),
    )
    print("Minimum |Z|", abs(z).min())


def dataset(D):
    n, t, re, im, z, zp = D.T
    assert np.all(z != 0)
    good = (1 - 2 * (n % 2)) * z > 0
    assert good[1:250001].sum() == 220373
    ib = np.flatnonzero(good[:-2] & ~good[1:-1] & good[2:]) + 1
    # Require both neighbours to belong to the same 250k block.
    ib = ib[(ib % 250000 != 0) & (ib % 250000 != 1)]
    x = np.column_stack([re[ib], abs(im[ib])])
    y = log(abs(zp[ib] / z[ib]))
    print("First block, good points", good[1:250001].sum())
    for j in range(3):
        sub = (ib > 250000 * j) & (ib <= 250000 * (j + 1))
        print(
            "Block",
            j + 1,
            "isolated bad:",
            sub.sum(),
            "min viscosity:",
            np.exp(y[sub].min()),
        )
    return ib, t[ib], x, y


if __name__ == "__main__":
    D = generate()
    verify(D)
    dataset(D)
    np.save("local_work.npy", D)
