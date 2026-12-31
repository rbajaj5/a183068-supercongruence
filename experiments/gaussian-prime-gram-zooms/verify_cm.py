"""Rebuild cm_checks.csv using only Python's standard library.

Run python3 verify_cm.py from this directory. All tests use exact integers.
The unit root is lifted from the Gaussian trace. Independent binomial ratios
and Gaussian integer powers supply the data against which it is checked.
"""
from csv import DictWriter
from math import comb, isqrt
from pathlib import Path


def split_primes(limit):
    prime = bytearray([1]) * (limit + 1)
    prime[:2] = b'\0\0'
    for d in range(2, isqrt(limit) + 1):
        if prime[d]:
            prime[d*d::d] = bytes((limit - d*d)//d + 1)
    return [p for p in range(5, limit + 1, 4) if prime[p]]


def gaussian(p):
    """Choose the unique odd component a = 1 mod 4, with b > 0."""
    for x in range(1, isqrt(p) + 1, 2):
        b = isqrt(p - x*x)
        if x*x + b*b == p:
            return (x if x % 4 == 1 else -x), b
    raise ValueError('prime not split')


def gaussian_trace(a, b, exponent, mod):
    """Compute twice the real part of the Gaussian power modulo mod."""
    x, y = 1, 0
    while exponent:
        if exponent % 2:
            x, y = (x*a - y*b) % mod, (y*a + x*b) % mod
        a, b = (a*a - b*b) % mod, (2*a*b) % mod
        exponent //= 2
    return 2*x % mod


def valuation(x, p):
    if not x:
        raise ArithmeticError('zero residue, raise working precision')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def root(p, a, digits):
    """The unit solution to X^2 - 2a X + p = 0, by contraction."""
    mod = p**digits
    u = 2*a % p
    for _ in range(digits - 1):
        u = (2*a - p*pow(u, -1, mod)) % mod
    assert u % p and (u*u - 2*a*u + p) % mod == 0
    return u


def recover_trace(p, R1):
    """CRT with the fixed 2-adic residue and a centered representative."""
    u = pow(R1, 4, p*p)
    t = u + p*p * (((2*p*p - u)*pow(p*p, -1, 64)) % 64)
    if t > 32*p*p:
        t -= 64*p*p
    assert abs(t) <= 2*p*p
    return t


def rows():
    for p in split_primes(10000):
        a, b = gaussian(p)
        t1 = 2*(a**4 - 6*a*a*b*b + b**4)
        q, r, prev_binom = p, 1, 1
        while r == 1 or q <= 100000:
            m = (q - 1)//4
            binom = comb(2*m, m)
            assert binom % p and prev_binom % p
            digits = 3*r + 6
            mod = p**digits
            u = root(p, a, digits)
            R = binom * pow(prev_binom, -1, mod) * pow(-4, -((q - q//p)//4), mod) % mod
            error = (R * pow(u, -1, mod) - 1) % mod
            v = valuation(error, p)
            assert v >= 2*r
            h = sum(pow(j, -2, q) for j in range(1, m+1) if j % p) % q
            assert (16*error - q*q*h) % (q**3) == 0
            if r == 1:
                trace = recover_trace(p, R)
                assert trace == t1
            else:
                # Test the one-step formula whenever both levels are included.
                step = (R * pow(prev_R, -1, prev_q**3) - 1) % (prev_q**3)
                assert (16*step - (p*p-1)*prev_q**2*prev_h) % prev_q**3 == 0
                assert h % prev_q == prev_h
            vals = []
            for k in (1, 2, p, p*p):
                prediction = (pow(R, 4*k, mod) + pow(p, 4*k, mod)*pow(R, -4*k, mod)) % mod
                actual = gaussian_trace(a, b, 4*k, mod)
                vals.append(valuation((prediction - actual) % mod, p))
                assert vals[-1] == v + valuation(k, p)
            yield dict(p=p, r=r, q=q, a=a, b=b, R_mod_q3=R % q**3,
                       alpha_mod_q3=u % q**3, H2_mod_q=h,
                       relative_error_over_q2_mod_q=(error//(q*q)) % q,
                       T1_from_R1_CRT=trace, v_unit=v, v_k1=vals[0], v_k2=vals[1],
                       v_kp=vals[2], v_kp2=vals[3])
            prev_binom, prev_R, prev_q, prev_h = binom, R, q, h
            q *= p
            r += 1


def main():
    if not __debug__:
        raise RuntimeError('Run Python with assertions enabled')
    tab = list(rows())
    assert len(tab) == 651
    exceptional = {x['p'] for x in tab if x['r'] == 1 and x['H2_mod_q'] == 0}
    assert exceptional == {149, 241}
    assert {x['p']: x['H2_mod_q'] for x in tab if x['r'] == 2 and x['p'] in exceptional} == {
        149: 149*29, 241: 241*43}
    assert all(x['v_unit'] == 2*x['r'] + (x['p'] in exceptional) for x in tab)
    path = Path(__file__).with_name('cm_checks.csv')
    with path.open('w', newline='', encoding='utf-8') as f:
        w = DictWriter(f, fieldnames=list(tab[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(tab)
    primes = sum(x['r'] == 1 for x in tab)
    extra = [(x['p'], x['r'], x['v_unit']) for x in tab if x['v_unit'] > 2*x['r']]
    print(f'{primes} split primes, {len(tab)} ratios, {len(tab)-primes} adjacent pairs, '
          f'{4*len(tab)} harmonic valuations')
    print('Above 2r (p, r, valuation)', extra)


if __name__ == '__main__':
    main()
