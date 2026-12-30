"""Exact finite algebra checks for RECTBOX-S3. Run with assertions enabled."""
from fractions import Fraction
from itertools import product

SIGNS = (1, -1, 1, -1, -1, 1)


def forms(y, z, c):
    return (y, y+c, z, z+c, y+z, y+z+c)


def signed(xs):
    return sum(sign*x for sign, x in zip(SIGNS, xs, strict=True))


def check_primitives():
    # On Z=Y^2+bY+d, a_0,a_1,a_2,a_4 span the four cubic coefficients.
    # Test the same change of basis on normalized quadratic primitives.
    count = 0
    for c, b, d, center in product((-5, 1, 7), (-3, 0, 2), (0, 3), (-2, 4)):
        def point(y, b=b, c=c, d=d):
            return forms(y, y*y+b*y+d, c)

        def rebuild(xs, b=b, c=c):
            a, h, z, u = (xs[i] for i in (0, 1, 2, 4))
            return (a, h, z, -z-(2*c-b)*a+b*h, u,
                    -u+(2*c-b-1)*a-(b+1)*h)

        values = point(center)
        for y in range(-4, 5):
            q = point(y)
            dq = forms(1, 2*y+b, 0)
            assert signed(v*v for v in q) == -c*c
            deriv = tuple(e*v*w for e, v, w in zip(SIGNS, q, dq))
            prim = tuple(e*(v*v-w*w) for e, v, w in zip(SIGNS, q, values))
            assert rebuild(deriv) == deriv
            assert rebuild(prim) == prim
            count += 1
    return count


def check_centers():
    # Shifts of the active Y,Z,U forms. None means the form is absent.
    count = 0
    for a, b, g in product((0, 1), (None, 0, 1), (None, 0, 1)):
        if b is None and g is None:
            continue
        if None not in (b, g) and g != a+b:
            continue
        delta = b if b is not None else g-a
        assert delta in (-1, 0, 1)
        assert g is None or g == a+delta
        assert b is None or b == delta
        # Coordinates of the center in units of c.
        center = (-a, -delta)
        assert center[0]+a == 0
        assert b is None or center[1]+b == 0
        assert g is None or sum(center)+g == 0
        count += 1
    return count


def check_moments():
    # Constant, linear and quadratic terms in the finite average as a
    # polynomial of the number L of samples. Its value at L=0 is the limit.
    count = 0
    for p, n, u in product((5, 7, 11, 13), (1, 2, 3), range(-9, 10)):
        m = p**n
        r = u % m
        for length in (1, p, p*p):
            total = sum((r+m*j)**2-u*u for j in range(length))
            limit = r*(r-m)+Fraction(m*m, 6)-u*u
            correction = length*(r*m-Fraction(m*m, 2))+Fraction((m*length)**2, 3)
            assert Fraction(total, length) == limit+correction
            count += 1
    return count


def check_carries():
    count = 0
    branches = set()
    for m in (5, 7, 11, 13, 25, 49):
        f = [i*(i-m) for i in range(m)]
        for k, a, b in product(range(1, m), range(m), range(m)):
            e, v = divmod(a+b, m)
            dy, dz, du = (int(r+k >= m) for r in (a, b, v))
            actual = signed(f[r % m] for r in forms(a, b, k))
            check = (-k*k+m*k-2*m*k*e
                     + 2*m*(dy*(a+k-m)+dz*(b+k-m)-du*(v+k-m)))
            assert actual == check
            if dy == dz == du:
                branches.add((e, dy))
                if e == dy:
                    target = k*(k-m)
                elif e:
                    target = k*(k+m)
                else:
                    target = (m-k)*(2*m-k)
                assert -actual == target and abs(target) >= m-1
            count += 1
    assert len(branches) == 4
    return count


def check_pigeonhole():
    # Sample generic points. An equal left side in (8) for two points
    # sharing a mask must force all three translation carries to agree.
    count = 0
    for p in (5, 7, 11, 13):
        m = p**3
        points = [(y, y*y) for y in (1+p*i for i in range(17))]
        for a, b in product((-1, 0, 1), repeat=2):
            if a or b:
                assert len({(a*y+b*z) % m for y, z in points}) == 17
        for k in range(p, m, p):
            seen = set()
            masks = set()
            for y, z in points:
                a, b = y % m, z % m
                e, v = divmod(a+b, m)
                mask = (e, a+k >= m, b+k >= m, v+k >= m)
                masks.add(mask)
                score = signed(r*(r-m) for r in (u % m for u in forms(y, z, k)))
                if (mask, score) in seen:
                    assert mask[1] == mask[2] == mask[3]
                seen.add((mask, score))
            assert len(masks) < len(points)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    print(f"{check_primitives()} primitive identities, {check_centers()} center patterns, "
          f"{check_moments()} finite averages, {check_carries()} carry identities, "
          f"{check_pigeonhole()} sets of 17 points passed.")
