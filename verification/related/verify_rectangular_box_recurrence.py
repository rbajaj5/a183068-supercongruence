"""Check the rational shift, series, Laurent extraction and term obstruction.

Run from the repository root. Positive degrees here are controls only.
"""
from fractions import Fraction
from math import comb, prod

from rectangular_box_expressions import expression_tables, hits, match
from rectangular_box_levels import evaluate, level_series, prepare
from rectangular_box_recurrence import (
    extract,
    moments,
    numerator_series,
    recurrence_law,
    residual,
    series,
    survivor,
)


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def check_shift(box, p, n):
    """Compare every coefficient of A(t+1)-A(t) with the geometric RHS."""
    x, y, z = box
    mod = p**n
    a = numerator_series(box, p, n)
    require(not any(a[1::2]) and a[0] == 0, (box, p, "even"))
    rhs = [0]*len(a)
    for k in (x, y, z, x+y+z, -x-y, -y-z, -x-z):
        scale = abs(k)*p
        for u in range(1, scale):
            if u % p:
                inv = pow(u, -1, mod)
                term = (1 if k > 0 else -1)*scale**2*inv
                for i in range(n):
                    rhs[i] = (rhs[i]+term) % mod
                    term = -term*scale*inv % mod
    for j, value in enumerate(rhs):
        lhs = sum(comb(i, j)*a[i] for i in range(j+1, len(a)))
        require(lhs % mod == value, (box, p, n, "shift", j))


def check_series(box, p, n):
    direct = level_series(*box, p, n)
    g = series(box, p, n)
    require(g[:n] == direct and not any(g[n:]), (box, p, n, "series"))
    old = prepare(direct, p, n)
    expected = None if old is None else (old.content, old.polynomial)
    require(extract(g, p, n) == expected, (box, p, n, "prepared"))


def multiply(a, b):
    result = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i+j] += x*y
    return result


def check_laurent(p, n):
    # Include a repeated unit root, a zero root, a ramified quadratic
    # and a polynomial of maximal degree allowed by Newton division.
    for w in ([1], [0, 1], [4, -4, 1], [-p, 0, 1], [0, p*p, -2*p, 1],
              [1]*(p-1)+[1]):
        for unit in ([2], [-1, 0, p], [1+p, p, p**2, 0, -p]):
            h = multiply(w, unit)
            g = [p**3*a for a in h]
            actual = extract(g, p, n+3)
            expected = (3, tuple(a % p**n for a in w))
            require(actual == expected, (p, n, w, unit, actual))
            if w == [4, -4, 1]:
                require(moments(h, 2, p, n) == [4 % p**n, 8 % p**n], "power sums")


def check_centered(box, p, mu, d):
    # G(T)-G((p+1)^2) deliberately has a prescribed root.
    for n in (1, 3, 8):
        g = series(box, p, n+mu)
        g[0] -= evaluate(g, (p+1)**2, p**(n+mu))
        ref = prepare(g, p, n+mu)
        content, w = extract(g, p, n+mu)
        require((content, len(w)-1) == (mu, d), (box, "control degree"))
        require(ref is not None and ref.polynomial == w, (box, n, w))
        require(evaluate(w, (p+1)**2, p**n) == 0, (box, "prescribed root"))
        if d == 1:
            require(residual(((p+1)**2, 1), w[0], p, n) == n, "known equality")


def check_modified():
    """M6 changes the RHS by a rational first difference at (2,2,1)."""
    p, n = 7, 20
    mod = p**n

    def cell(q):
        return prod((1-(p*q/i)**2)**(p-i) for i in range(1, p))

    u = cell(Fraction(3, 2))/cell(Fraction(1))
    a = 64*(u-1)
    require(a.numerator % p**4 == 0 and a.numerator % p**5, "M6 order")
    require(a.denominator % p, "M6 denominator")
    g = series((2, 2, 1), p, n)
    # For i>n, 4i-v_7(i) > n. Cancel p-powers in Q before reducing.
    g.extend([0]*(3*n))
    for i in range(1, n+1):
        b = (-a)**i/(20*i)
        g[3*i-2] += b.numerator*pow(b.denominator, -1, mod)
    expected = (4, (-pow(4, -1, p**(n-4)) % p**(n-4), 1))
    require(extract(g, p, n) == expected, "M6 exact linear factor prefix")
    law = prepare(g, p, n)
    require(law is not None and law.polynomial == expected[1], "M6 lift")
    for s in range(10):
        require(law.order(p**(2*s), p) == 4, ("M6 levels", s))


def check_residuals():
    p = 5
    # Necessary at one precision, sufficient when it persists for all n.
    require(residual((0, 0, 1), p, p, 2) == 2, "multiple residue")
    require(not hits((0, 0, 1), p, p, 2), "multiple root")
    require([residual((-1, 1), 1+p**3, p, n) for n in range(1, 7)]
            == [1, 2, 3, 3, 3, 3], "stabilization")
    require(survivor(1, p, 5, 4) == "1", "known elementary term")
    require(survivor(137, p, 6, 4) is None, "finite exclusion")
    require(match(137, p, 6, 4) is None, "independent branch test")
    count = 0
    for table in expression_tables(p, 4, 5):
        for poly in table:
            for w in (0, 1, 2, 5, 17, 25, 125, 137):
                if residual(poly, w, p, 4) < 4:
                    require(not hits(poly, w, p, 4), (poly, w))
                    count += 1
    return count


def main():
    boxes = ((1, 1, 1), (1, 1, 18), (1, 2, 2), (1, 2, 3), (5, 5, 15),
             (7, 2, 5), (11, 1, 10), (2, 3, 20))
    for p in (5, 7, 11, 13):
        for box in boxes:
            check_shift(box, p, 15)
            for n in (1, 4, 5, 8, 13, 17):
                check_series(box, p, n)
            require(recurrence_law(box, p, 8) == (4, (1,)), (box, p))
        for n in (1, 2, 4, 8):
            check_laurent(p, n)
    for p, mu in ((2, 2), (3, 4)):
        require(recurrence_law((p, p, p), p, 6) == (mu, (1,)), p)
    for args in [((0, 1, 1), 7, 2), ((1, 1, 1), 9, 2), ((1, 1, 1), 5, 0)]:
        try:
            recurrence_law(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    check_centered((1, 1, 1), 7, 6, 1)
    check_centered((1, 1, 18), 11, 8, 2)
    check_modified()
    print("Passed 32 shifts, 192 series comparisons, 288 Laurent controls,")
    print("6 centered controls and", check_residuals(), "polynomial exclusions.")
    print("M6 modified factor passed at 16 digits and ten levels.")
    print("All unmodified boxes have W=1. No infinite growth test is inferred.")


if __name__ == "__main__":
    main()
