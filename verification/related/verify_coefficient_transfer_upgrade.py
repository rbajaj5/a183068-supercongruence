#!/usr/bin/env python3
"""Focused exact checks for coefficient-transfer research, using only stdlib.

The finite checks here are evidence and regression tests, not infinite proofs.
They cover the strengthened signed A113424 tower, its logarithmic derivative,
the unnormalized c=1 unequal-weight root family, and exploratory bad-prime bounds.
Independent polynomial calculations validate the coefficient recurrence on a
small set of cases, including negative powers and the c=N=1 boundary.

Run from any directory. By default JSON and a readable summary are written to
verification/results/ next to this script's parent directory.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
import json
from math import factorial
from pathlib import Path


@lru_cache(None)
def factorial_ratio(weights: tuple[int, ...], n: int) -> int:
    assert weights and all(d > 0 for d in weights) and n >= 0
    numerator = factorial(sum(weights) * n)
    denominator = 1
    for d in weights:
        denominator *= factorial(d * n)
    assert numerator % denominator == 0
    return numerator // denominator


@lru_cache(None)
def normalized_ratio(weights: tuple[int, ...], c: int, n: int) -> Fraction:
    assert c > 0
    return Fraction(factorial_ratio(weights, n), c)


@lru_cache(None)
def e_coefficient(weights: tuple[int, ...], c: int, t: int, N: int) -> Fraction:
    """[x^N] E^t, E=exp(sum_{m>=1} A(m)/(c*m) x^m)."""
    assert N >= 0 and c > 0
    bs = [normalized_ratio(weights, c, m) for m in range(N + 1)]
    # This fast path tests every division. It does not presume E is integral.
    if all(b.denominator == 1 for b in bs[1:]):
        ints = [b.numerator for b in bs]
        coeffs = [1]
        for n in range(1, N + 1):
            numerator = t * sum(ints[m] * coeffs[n - m] for m in range(1, n + 1))
            if numerator % n:
                break
            coeffs.append(numerator // n)
        else:
            return Fraction(coeffs[N])
    coeffs = [Fraction(1)]
    for n in range(1, N + 1):
        coeffs.append(Fraction(t, n) * sum(
            (bs[m] * coeffs[n - m] for m in range(1, n + 1)), Fraction(0)))
    return coeffs[N]


def root_coefficient(weights: tuple[int, ...], c: int, N: int) -> Fraction:
    """[x^N] F, where [x^n]F^(c*n)=A(n) and F(0)=1."""
    if N == 0:
        return Fraction(1)
    if N == 1:
        return normalized_ratio(weights, c, 1)
    t = 1 - c * N
    return e_coefficient(weights, c, t, N) / t


@lru_cache(None)
def q_coefficient(weights: tuple[int, ...], c: int, k: int, N: int) -> Fraction:
    """Q_N(k)=[x^N]F^(k*N), allowing negative integer k."""
    assert N > 0
    if k == 0:
        return Fraction(0)
    if k == c:
        return Fraction(factorial_ratio(weights, N))
    return Fraction(k, k - c) * e_coefficient(weights, c, (k - c) * N, N)


@lru_cache(None)
def u_coefficient(weights: tuple[int, ...], c: int, k: int, N: int) -> Fraction:
    """U_N(k)=[x^(N-1)] F' F^(k*N-1); Q_N(k)=k U_N(k).

    At k=0 this is the logarithmic-derivative sequence L(N).
    """
    assert N > 0
    if k:
        return q_coefficient(weights, c, k, N) / k
    return e_coefficient(weights, c, -c * N, N) / (-c)


def degree_slope_coefficient(weights: tuple[int, ...], c: int, K: int,
                             R: int, N: int) -> Fraction:
    """[x^(K*N)]F^(R*N), with K positive and R signed."""
    assert K > 0 and N > 0
    if R == 0:
        return Fraction(0)
    if R == c*K:
        return Fraction(factorial_ratio(weights, K*N))
    s = R-c*K
    return Fraction(R, s) * e_coefficient(weights, c, s*N, K*N)


def valuation(value: Fraction | int, p: int) -> int | None:
    """None denotes the valuation +infinity of zero."""
    value = Fraction(value)
    if value == 0:
        return None
    def integer_val(z: int) -> int:
        z = abs(z)
        answer = 0
        while z % p == 0:
            z //= p
            answer += 1
        return answer
    return integer_val(value.numerator) - integer_val(value.denominator)


def poly_mul(a: list[Fraction], b: list[Fraction], N: int) -> list[Fraction]:
    answer = [Fraction(0)] * (N + 1)
    for i, x in enumerate(a[:N + 1]):
        for j, y in enumerate(b[:N + 1 - i]):
            answer[i + j] += x * y
    return answer


def poly_inverse(a: list[Fraction], N: int) -> list[Fraction]:
    assert a[0] == 1
    inverse = [Fraction(1)]
    for n in range(1, N + 1):
        inverse.append(-sum((a[i] * inverse[n-i]
                             for i in range(1, min(n, len(a)-1)+1)), Fraction(0)))
    return inverse


def poly_power(a: list[Fraction], k: int, N: int) -> list[Fraction]:
    if k < 0:
        a = poly_inverse(a, N)
        k = -k
    answer = [Fraction(1)] + [Fraction(0)] * N
    while k:
        if k & 1:
            answer = poly_mul(answer, a, N)
        a = poly_mul(a, a, N)
        k //= 2
    return answer


def direct_root(weights: tuple[int, ...], c: int, N: int) -> list[Fraction]:
    """Independent triangular construction; does not use E or Lagrange inversion."""
    f = [Fraction(1)]
    for n in range(1, N + 1):
        lower = poly_power(f, c * n, n)[n]
        f.append(Fraction(factorial_ratio(weights, n) - lower, c * n))
    return f


def independent_validation() -> dict:
    checks = 0
    for weights, c in (((1, 2, 3), 60), ((1, 1, 2), 1), ((1, 3, 3), 1)):
        N = 7
        f = direct_root(weights, c, N)
        for n, value in enumerate(f):
            assert value == root_coefficient(weights, c, n)
            checks += 1
        for n in (1, 2, 4, 7):
            derivative = [(i+1) * f[i+1] for i in range(n)]
            for k in sorted({-2, 0, 1, c, c+7}):
                direct_q = poly_power(f, k*n, n)[n]
                direct_u = poly_mul(derivative, poly_power(f, k*n-1, n-1), n-1)[n-1]
                assert direct_q == q_coefficient(weights, c, k, n)
                assert direct_u == u_coefficient(weights, c, k, n)
                assert direct_q == k * direct_u
                checks += 3
        for t in (-5, 1, 12):
            degree = 5
            log = [Fraction(0)] + [t * normalized_ratio(weights, c, m) / m
                                     for m in range(1, degree+1)]
            power = [Fraction(1)] + [Fraction(0)] * degree
            exp = power.copy()
            for ell in range(1, degree+1):
                power = poly_mul(power, log, degree)
                exp = [x + y/factorial(ell) for x, y in zip(exp, power)]
            assert exp[degree] == e_coefficient(weights, c, t, degree)
            checks += 1
        for K, n in ((2, 2), (3, 2), (7, 1)):
            for R in (-2, 1, c*K, c*K+7):
                direct = poly_power(f, R*n, K*n)[K*n]
                assert direct == degree_slope_coefficient(weights, c, K, R, n)
                checks += 1
    return {'checks': checks, 'passed': True,
            'methods': ['triangular root construction', 'signed polynomial powers',
                        'direct logarithmic derivative', 'truncated exponential']}


def tower_record(weights: tuple[int, ...], c: int, p: int, n: int, j: int,
                 k: int, loss: int = 0) -> dict:
    N, M = n * p**j, n * p**(j-1)
    vp_n = valuation(n, p)
    h = j + vp_n
    uN, uM = u_coefficient(weights, c, k, N), u_coefficient(weights, c, k, M)
    difference = uN - uM
    vp_u = valuation(difference, p)
    target = max(0, 3*h-loss)
    integer = uN.denominator == uM.denominator == 1
    passed = integer and (vp_u is None or vp_u >= target)
    result = {'weights': weights, 'c': c, 'p': p, 'n': n, 'j': j, 'k': k,
              'N': N, 'M': M, 'v_p_n': vp_n,
              'sequence': 'logarithmic derivative' if k == 0 else 'Q_N(k)/k',
              'normalized_difference': str(difference), 'valuation': vp_u,
              'target_exponent': target, 'integer': integer, 'passed': passed}
    if k:
        delta = q_coefficient(weights, c, k, N) - q_coefficient(weights, c, k, M)
        assert delta == k * difference
        modulus = abs(k) * p**target
        result.update({'Q_difference': str(delta), 'Q_valuation': valuation(delta, p),
                       'full_modulus': str(modulus),
                       'full_integer_divisibility': delta.denominator == 1 and delta.numerator % modulus == 0})
        assert result['full_integer_divisibility'] == passed
    return result


def check_a113424() -> list[dict]:
    records = []
    cases = {7: [(1, 1), (2, 1), (1, 2), (7, 1), (14, 1)],
             11: [(1, 1), (2, 1)]}
    for p, index_cases in cases.items():
        for n, j in index_cases:
            for k in (-60-p, -60, -p, -1, 0, 1, p, p*p, 60, 60+p):
                records.append(tower_record((1, 2, 3), 60, p, n, j, k))
    assert all(r['passed'] for r in records)
    return records


def check_safe_c1() -> list[dict]:
    records = []
    for weights in ((1, 1, 2), (1, 2, 3), (1, 3, 3), (1, 2, 2, 5)):
        for p in (5, 7):
            assert sum(d % p != 0 for d in weights) >= 3
            for n, j in ((1, 1), (2, 1), (1, 2)):
                for k in (-2, -1, 0, 1, p, p+1):
                    record = tower_record(weights, 1, p, n, j, k)
                    record['p_unit_part_count'] = sum(d % p != 0 for d in weights)
                    records.append(record)
    assert all(r['passed'] for r in records)
    return records


def explore_small_primes() -> list[dict]:
    """Candidate losses are exploratory; failures are recorded, not suppressed."""
    records = []
    cases = {2: [(1, j) for j in range(1, 5)] + [(3, j) for j in range(1, 4)] + [(2, 1)],
             3: [(1, j) for j in range(1, 4)] + [(2, j) for j in range(1, 3)] + [(3, 1)],
             5: [(1, j) for j in range(1, 4)] + [(2, j) for j in range(1, 3)] + [(5, 1)]}
    for p, index_cases in cases.items():
        loss = 2 if p == 2 else 1
        slopes = sorted({-60, -p, -1, 0, 1, 2, p, p*p, 60, 60+p})
        for n, j in index_cases:
            for k in slopes:
                record = tower_record((1, 2, 3), 60, p, n, j, k, loss)
                record['candidate_loss'] = loss
                record['status'] = 'finite exploratory evidence; not proved here'
                records.append(record)
    return records


def check_degree_slopes() -> list[dict]:
    """Focused tests of K=2 and K=p, with signed/exceptional exponent slopes.

    For K>1, global divisibility by R is not automatic. Only the stated p-adic
    valuation is tested. Indeed K*b=R*[x^(K*N-1)]F'F^(R*N-1).
    """
    records = []
    cases = [((1, 2, 3), 60, 7, 2), ((1, 2, 3), 60, 7, 7),
             ((1, 1, 2), 1, 5, 2), ((1, 1, 2), 1, 5, 5)]
    for weights, c, p, K in cases:
        n, j = 1, 1
        N, M = p, 1
        for R in sorted({-1, 1, p, c*K, c*K+p}):
            big = degree_slope_coefficient(weights, c, K, R, N)
            small = degree_slope_coefficient(weights, c, K, R, M)
            delta = big-small
            vp = valuation(delta, p)
            target = 3*j + valuation(R, p)
            passed = big.denominator == small.denominator == 1 and (vp is None or vp >= target)
            record = {'weights': weights, 'c': c, 'p': p, 'K': K, 'R': R,
                      'n': n, 'j': j, 'N': N, 'M': M, 'degree_N': K*N,
                      'difference': str(delta), 'difference_divided_by_R': str(delta/R),
                      'valuation': vp, 'target_exponent': target, 'passed': passed,
                      'exceptional_R_equals_cK': R == c*K,
                      'p_divides_K': K % p == 0,
                      'p_divides_R_minus_cK': (R-c*K) % p == 0}
            records.append(record)
    assert all(r['passed'] for r in records)
    return records


def exact_counterexamples() -> list[dict]:
    examples = []
    for p, n, j, k in ((5, 1, 1, 1), (3, 1, 1, 1), (2, 1, 1, 2), (2, 1, 2, 1)):
        record = tower_record((1, 2, 3), 60, p, n, j, k)
        assert not record['passed']
        examples.append(record)
    examples.append({'type': 'global normalization fails', 'weights': [1, 3, 3], 'c': 140,
                     'A2': 84084, 'F2': str(root_coefficient((1, 3, 3), 140, 2)),
                     'derivation': '280*f2 + choose(280,2) = 84084, hence f2=804/5'})
    assert examples[-1]['F2'] == '804/5'
    return examples


def summarize(records: list[dict]) -> dict:
    finite = [r for r in records if r['valuation'] is not None]
    return {'checks': len(records), 'passed': sum(r['passed'] for r in records),
            'failed': sum(not r['passed'] for r in records),
            'log_derivative_checks': sum(r['k'] == 0 for r in records),
            'negative_slope_checks': sum(r['k'] < 0 for r in records),
            'p_divisible_nonzero_slope_checks': sum(r['k'] != 0 and r['k'] % r['p'] == 0 for r in records),
            'p_divisible_index_n_checks': sum(r['n'] % r['p'] == 0 for r in records),
            'max_coefficient_index': max(r['N'] for r in records),
            'sharp_cases': sum(r['valuation'] == r['target_exponent'] for r in finite),
            'minimum_slack': min(r['valuation'] - r['target_exponent'] for r in finite)}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out-dir', type=Path,
                        default=Path(__file__).resolve().parents[1] / 'results')
    args = parser.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)
    validation = independent_validation()
    a113424 = check_a113424()
    c1 = check_safe_c1()
    degree_slopes = check_degree_slopes()
    small = explore_small_primes()
    counterexamples = exact_counterexamples()
    by_prime = {str(p): summarize([r for r in small if r['p'] == p]) for p in (2, 3, 5)}
    summary = {'research_date': '2026-12-02', 'arithmetic': 'exact integers and Fraction; no floating point',
               'status': 'finite verification; the script itself does not prove infinite statements',
               'a113424_strengthened': summarize(a113424),
               'safe_c1_unequal_weight_transfer': summarize(c1),
               'general_degree_slopes': {'checks': len(degree_slopes),
                   'passed': sum(r['passed'] for r in degree_slopes),
                   'failed': sum(not r['passed'] for r in degree_slopes),
                   'p_divisible_degree_slope_checks': sum(r['p_divides_K'] for r in degree_slopes),
                   'exceptional_R_equals_cK_checks': sum(r['exceptional_R_equals_cK'] for r in degree_slopes),
                   'max_coefficient_index': max(r['degree_N'] for r in degree_slopes)},
               'small_prime_exploration': by_prime, 'independent_validation': validation,
               'source_prs': ['https://github.com/lefttosolve2/open-math-agents/pull/122694',
                              'https://github.com/lefttosolve2/open-math-agents/pull/71613',
                              'https://github.com/lefttosolve2/open-math-agents/pull/54936']}
    full = {'summary': summary, 'a113424_strengthened': a113424,
            'safe_c1_unequal_weight_transfer': c1, 'general_degree_slopes': degree_slopes,
            'small_prime_exploration': small,
            'exact_counterexamples': counterexamples}
    (args.out_dir / 'coefficient_transfer_upgrade.json').write_text(json.dumps(full, indent=2) + '\n')
    (args.out_dir / 'coefficient_transfer_upgrade_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    lines = ['# Exact coefficient-transfer verification results', '',
             'Research date: 2026-12-02. All computations are exact. Finite checks are not proofs.', '',
             '| Group | Checks | Passed | Failed | Largest index |',
             '|---|---:|---:|---:|---:|']
    for label, info in [('Signed A113424 strengthened tower', summary['a113424_strengthened']),
                        ('Safe c=1 unequal-weight roots', summary['safe_c1_unequal_weight_transfer']),
                        ('General degree slopes K=2 and K=p', summary['general_degree_slopes'])] + [
                            (f'Exploratory p={p}', by_prime[str(p)]) for p in (2, 3, 5)]:
        lines.append(f"| {label} | {info['checks']} | {info['passed']} | {info['failed']} | {info['max_coefficient_index']} |")
    lines += ['', f"Independent direct identity checks: **{validation['checks']} passed**.", '',
              '## Interpretation', '',
              '- A113424 checks include negative slopes, k=60, p-divisible slopes, p-divisible n, and the logarithmic derivative at k=0.',
              '- For k nonzero the tested full modulus is |k| p^(3(j+v_p(n))); the normalized difference is Q_N(k)/k-Q_M(k)/k.',
              '- The c=1 examples are weights (1,1,2), (1,2,3), (1,3,3), and (1,2,2,5). Each tested prime has at least three unit weights. No unproved c=A(1) integrality assumption is used.',
              '- The c=1 tests concern the coefficient-root F side directly, rather than only the exponential companion.',
              '- General degree-slope tests use [x^(K*N)]F^(R*N), K=2 and K=p, including negative R, p-divisible R, R=c*K, and R-c*K divisible by p. They test v_p(delta)>=3*v_p(N)+v_p(R), without assuming global divisibility by R.',
              '- Small-prime candidate losses on the normalized difference are 2 at p=2 and 1 at p=3 or p=5. Their success in this bounded scan does not establish an infinite bound.',
              '- The small-prime scan includes the logarithmic derivative. Some levels gain additional valuation; no eventual pattern is inferred.', '',
              '## Exact obstructions to broader claims', '',
              '- A113424 p=5: Q_5(1)-Q_1(1)=1354947150, with valuation 2.',
              '- A113424 p=3: Q_3(1)-Q_1(1)=22401, with valuation 2.',
              '- A113424 p=2: Q_2(2)-Q_1(2)=228, with valuation 2; after dividing by k=2 the valuation is 1.',
              '- A113424 p=2 at j=2: Q_4(1)-Q_2(1)=5268912, with valuation 4.',
              '- Weights (1,3,3), normalized by c=140: F_2=804/5, so unrestricted global normalized integrality is false.', '',
              '## Reproduce', '',
              'Run `python verification/related/verify_coefficient_transfer_upgrade.py` from the repository root.',
              'The full JSON records every tested parameter, exact normalized difference, valuation, and target exponent.', '']
    (args.out_dir / 'coefficient_transfer_upgrade_results.md').write_text('\n'.join(lines))
    print(json.dumps(summary, indent=2))


if __name__ == '__main__':
    main()
