#!/usr/bin/env python3
"""Exact Newton-interior and beta_p pilot for a natural multinomial Laurent polynomial.

This uses only the Python standard library. Ranks are finite computations over F_p.
It does not claim smoothness, a cohomological realization, a unit-root theorem,
or a new supercongruence. The fixed indexing set comes from the characteristic-zero
Newton polytope, including at specializations where the polynomial degenerates.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from math import comb
from pathlib import Path


def compositions(total: int, length: int, minimum: int = 0):
    if length == 1:
        if total >= minimum:
            yield (total,)
        return
    for first in range(minimum, total - minimum * (length - 1) + 1):
        for tail in compositions(total - first, length - 1, minimum):
            yield (first,) + tail


def multinomial(total: int, entries: tuple[int, ...]) -> int:
    if any(x < 0 for x in entries) or sum(entries) != total:
        return 0
    answer, left = 1, total
    for x in entries:
        answer *= comb(left, x)
        left -= x
    return answer


def interior_points(weights: tuple[int, ...]):
    return [
        tuple(a - d for a, d in zip(alpha, weights))
        for alpha in compositions(sum(weights), len(weights), 1)
    ]


def beta_polynomials(weights: tuple[int, ...], p: int, points):
    """Rows u, columns v; polynomial coefficients indexed by j=0,...,p-1."""
    D = sum(weights)
    return [
        [
            [
                (
                    comb(p - 1, j)
                    * (-1 if j % 2 else 1)
                    * multinomial(
                        D * j,
                        tuple(j * d + p * vi - ui for d, ui, vi in zip(weights, u, v)),
                    )
                ) % p
                for j in range(p)
            ]
            for v in points
        ]
        for u in points
    ]


def evaluate(coefficients, t: int, p: int) -> int:
    value = 0
    for a in reversed(coefficients):
        value = (value * t + a) % p
    return value


def evaluate_matrix(polynomials, t: int, p: int):
    return [[evaluate(a, t, p) for a in row] for row in polynomials]


def rank_mod_p(matrix, p: int) -> int:
    a = [[x % p for x in row] for row in matrix]
    if not a:
        return 0
    rank, columns = 0, len(a[0])
    for col in range(columns):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][col], -1, p)
        a[rank] = [(x * inv) % p for x in a[rank]]
        for row in range(rank + 1, len(a)):
            factor = a[row][col]
            if factor:
                a[row] = [(x - factor * y) % p for x, y in zip(a[row], a[rank])]
        rank += 1
        if rank == len(a):
            break
    return rank


def multiply_laurent_mod_p(a, b, p: int):
    result = {}
    for u, cu in a.items():
        for v, cv in b.items():
            w = tuple(x + y for x, y in zip(u, v))
            result[w] = (result.get(w, 0) + cu * cv) % p
    return {w: c for w, c in result.items() if c}


def direct_laurent_power(weights: tuple[int, ...], p: int, t: int):
    """Independent product expansion of (1-t P)^(p-1), using r-1 lattice coordinates."""
    D, r = sum(weights), len(weights)
    zero = (0,) * (r - 1)
    f = {zero: 1}
    for alpha in compositions(D, r):
        exponent = tuple(alpha[i] - weights[i] for i in range(r - 1))
        f[exponent] = (f.get(exponent, 0) - t * multinomial(D, alpha)) % p
    f = {u: a for u, a in f.items() if a}
    answer = {zero: 1}
    for _ in range(p - 1):
        answer = multiply_laurent_mod_p(answer, f, p)
    return answer


def run():
    checks = {"interior_counts": 0, "point_memberships": 0,
              "direct_laurent_matrix_entries": 0, "origin_period_values": 0}
    count_inputs = [
        (1, 1, 1), (1, 1, 2), (1, 2, 3),
        (2, 2, 2), (1, 1, 1, 1), (1, 1, 1, 2),
    ]
    interior_counts = []
    for weights in count_inputs:
        points = interior_points(weights)
        expected = comb(sum(weights) - 1, len(weights) - 1)
        assert len(points) == expected
        assert len(points) == len(set(points))
        assert ((len(points) == 1) == all(d == 1 for d in weights))
        assert (0,) * len(weights) in points
        checks["interior_counts"] += 1
        for u in points:
            assert sum(u) == 0
            assert all(ui > -di for ui, di in zip(u, weights))
            checks["point_memberships"] += 1
        interior_counts.append({"weights": weights, "D": sum(weights), "count": expected})

    cases = []
    for weights in [(1, 1, 1), (1, 1, 2), (1, 2, 3)]:
        points = interior_points(weights)
        origin = points.index((0,) * len(weights))
        prime_results = []
        for p in [5, 7, 11]:
            polynomials = beta_polynomials(weights, p, points)
            direct = direct_laurent_power(weights, p, 1)
            at_one = evaluate_matrix(polynomials, 1, p)
            for i, u in enumerate(points):
                for j, v in enumerate(points):
                    exponent = tuple(p * vi - ui for ui, vi in zip(u[:-1], v[:-1]))
                    assert at_one[i][j] == direct.get(exponent, 0)
                    checks["direct_laurent_matrix_entries"] += 1
            ranks = []
            origin_values = []
            for t in range(p):
                matrix = evaluate_matrix(polynomials, t, p)
                ranks.append(rank_mod_p(matrix, p))
                expected_period = sum(
                    multinomial(sum(weights) * j, tuple(d * j for d in weights))
                    * pow(t, j, p)
                    for j in range(p)
                ) % p
                assert matrix[origin][origin] == expected_period
                checks["origin_period_values"] += 1
                origin_values.append(expected_period)
            prime_results.append({
                "p": p,
                "ranks_by_t": ranks,
                "rank_histogram": {str(k): v for k, v in sorted(Counter(ranks).items())},
                "full_rank_t": [t for t, rank in enumerate(ranks) if rank == len(points)],
                "origin_entry_by_t": origin_values,
                "matrix_at_t_1": at_one,
                "direct_expansion_at_t_1_verified": True,
            })
        cases.append({
            "weights": weights,
            "D": sum(weights),
            "lattice_rank": len(weights) - 1,
            "interior_count": len(points),
            "points_in_row_and_column_order": points,
            "primes": prime_results,
        })

    return {
        "date": "2026-12-02",
        "status": "exact_finite_matrix_rank_pilot_not_a_cohomological_or_smoothness_certificate",
        "polynomial": "P=(x_1+...+x_r)^D / product_i x_i^d_i; f=1-tP; D=sum_i d_i",
        "lattice": "L={u in Z^r: sum_i u_i=0}; relative interior in L tensor R",
        "interior_count_theorem": "binomial(D-1,r-1); origin is unique iff all d_i=1 (r>=2)",
        "beta_definition": "beta_p(u,v)=[x^(p*v-u)](1-tP)^(p-1)",
        "beta_formula": "sum_{j=0}^{p-1} binomial(p-1,j)*(-t)^j*multinomial(D*j; j*d+p*v-u)",
        "invalid_multinomial_convention": "zero if any lower entry is negative or lower entries do not sum to upper entry",
        "specialization_warning": "Fixed characteristic-zero Newton indexing set is used even at t=0 or other degenerate specializations.",
        "finite_checks": checks,
        "interior_count_checks": interior_counts,
        "cases": cases,
        "sources": [
            "https://doi.org/10.1093/imrn/rnaa119",
            "https://doi.org/10.1093/imrn/rnaa120",
            "https://arxiv.org/pdf/1903.11155",
            "https://arxiv.org/pdf/1907.10390",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = Path(__file__).resolve().parents[2] / "results" / "multinomial_newton_boundary_results.json"
    parser.add_argument("--output", type=Path, default=default)
    args = parser.parse_args()
    result = run()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"output": str(args.output), "finite_checks": result["finite_checks"]}))
    for case in result["cases"]:
        for prime in case["primes"]:
            print(json.dumps({"weights": case["weights"], "interior_count": case["interior_count"],
                              "p": prime["p"], "ranks_by_t": prime["ranks_by_t"],
                              "full_rank_t": prime["full_rank_t"]}))


if __name__ == "__main__":
    main()
