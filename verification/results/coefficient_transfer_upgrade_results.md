# Exact coefficient-transfer verification results

Research date: 2026-12-02. All computations are exact. Finite checks are not proofs.

| Group | Checks | Passed | Failed | Largest index |
|---|---:|---:|---:|---:|
| Signed A113424 strengthened tower | 70 | 70 | 0 | 98 |
| Safe c=1 unequal-weight roots | 144 | 144 | 0 | 49 |
| General degree slopes K=2 and K=p | 19 | 19 | 0 | 49 |
| Exploratory p=2 | 72 | 72 | 0 | 24 |
| Exploratory p=3 | 60 | 60 | 0 | 27 |
| Exploratory p=5 | 60 | 60 | 0 | 125 |

Independent direct identity checks: **225 passed**.

## Interpretation

- A113424 checks include negative slopes, k=60, p-divisible slopes, p-divisible n, and the logarithmic derivative at k=0.
- For k nonzero the tested full modulus is |k| p^(3(j+v_p(n))); the normalized difference is Q_N(k)/k-Q_M(k)/k.
- The c=1 examples are weights (1,1,2), (1,2,3), (1,3,3), and (1,2,2,5). Each tested prime has at least three unit weights. No unproved c=A(1) integrality assumption is used.
- The c=1 tests concern the coefficient-root F side directly, rather than only the exponential companion.
- General degree-slope tests use [x^(K*N)]F^(R*N), K=2 and K=p, including negative R, p-divisible R, R=c*K, and R-c*K divisible by p. They test v_p(delta)>=3*v_p(N)+v_p(R), without assuming global divisibility by R.
- Small-prime candidate losses on the normalized difference are 2 at p=2 and 1 at p=3 or p=5. Their success in this bounded scan does not establish an infinite bound.
- The small-prime scan includes the logarithmic derivative. Some levels gain additional valuation; no eventual pattern is inferred.

## Exact obstructions to broader claims

- A113424 p=5: Q_5(1)-Q_1(1)=1354947150, with valuation 2.
- A113424 p=3: Q_3(1)-Q_1(1)=22401, with valuation 2.
- A113424 p=2: Q_2(2)-Q_1(2)=228, with valuation 2; after dividing by k=2 the valuation is 1.
- A113424 p=2 at j=2: Q_4(1)-Q_2(1)=5268912, with valuation 4.
- Weights (1,3,3), normalized by c=140: F_2=804/5, so unrestricted global normalized integrality is false.

## Reproduce

Run `python verification/related/verify_coefficient_transfer_upgrade.py` from the repository root.
The full JSON records every tested parameter, exact normalized difference, valuation, and target exponent.
