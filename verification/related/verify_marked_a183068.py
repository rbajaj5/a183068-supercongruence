"""A183068, marked floors, box tripling, and the 24 extra cancellations."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, gcd, lcm, prod




def F(n, k):
    return factorial(2*n+2*k)//(factorial(k)**4*factorial(n-k)**2)


def val(x, p=3):
    if not x:
        raise ValueError("zero")
    if isinstance(x, Q):
        return val(x.numerator,p)-val(x.denominator,p)
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def lift(a, j, p):
    # [x^j](1 + ((1+x)^p-1))^a from the binomial expansion in the inner series.
    return sum(comb(a,h)*sum((-1)**(h-i)*comb(h,i)*comb(p*i,j)
                             for i in range(h+1)) for h in range(min(j,a)+1))


def marked_checks():
    count = 0
    for p, limit in ((2,4), (3,3), (5,2), (7,2), (11,1)):
        for r in range(1,limit+1):
            mod = p**(2*r)
            for n in range(1,6):
                N = n*p**r
                for k in range(N+1):
                    w = F(N,k) % mod
                    u = F(N//p, k//p) % mod if k%p == 0 else 0
                    assert w == u
                    for j in range(5):
                        left = w*comb(4*k,j)*comb(2*(N-k),4-j)
                        right = 0 if k%p else u*lift(4*(k//p),j,p)*lift(2*((N-k)//p),4-j,p)
                        assert (left-right) % mod == 0
                        count += 1
    assert [F(2,j) for j in range(3)] == [6,720,2520]
    assert F(9,3)*12*comb(12,3) % 81 == 27
    a,b = F(23,1), F(69,3)
    assert (val(a),val(b),val(b-a)) == (4,4,6)
    assert (b//81)*12*comb(132,3) % 9 == (a//81)*lift(4,1,3)*lift(44,3,3) % 9 == 3
    print(count, "marked degree-four coefficient comparisons. Naive lift misses 27 mod 81.")


def law(a,b,m,t):
    return tuple(Q(comb(a*t,j)*comb(b*t,m-j),comb((a+b)*t,m)) for j in range(m+1))


def scaling():
    assert law(4,44,4,1) == tuple(Q(w,194580) for w in (135751,52976,5676,176,1))
    count = 0
    for p in (2,3,5,7,11):
        for r in range(1,7):
            t = p**r
            for a,b in ((4,44),(1,2),(3,45),(6,9),(11,7)):
                for m in range(2,min(12,t)+1):
                    row = law(a,b,m,t)
                    assert sum(row) == 1
                    assert sum(j*w for j,w in enumerate(row)) == Q(a*m,a+b)
                    for j in range(1,m):
                        assert val(row[j],p) == r+val(Q(a*b*m,(a+b)*j*(m-j)),p)
                        count += 1
    endpoint = (Q(11,12),0,0,0,Q(1,12))
    for r in range(1,41):
        row = law(4,44,4,3**r)
        defects = [val(w-y) for w,y in zip(row,endpoint)]
        assert defects == [r-2,r-2,r-1,r-2,r-2]
    print(count, "interior valuations. Five exact 3-adic errors through r=40.")


def profiles(m, h):
    if h == 1:
        yield (m,)
        return
    for j in range(m+1):
        for rest in profiles(m-j, h-1):
            yield (j,)+rest


def profile_valuation(sizes, taken, p, r):
    """The occupied-color formula. Assumes prime p and positive sizes."""
    m = sum(taken)
    if not 1 <= m <= p**r or len(sizes) != len(taken):
        raise ValueError("sample size outside the proved range or missing color")
    factors = [Q(c,d) for c,d in zip(sizes,taken) if d]
    return (len(factors)-1)*r + val(Q(m,sum(sizes))*prod(factors),p)


def six_colors():
    sizes = (1,1,1,1,22,22)
    count = 0
    for p in (2,3,5,7,11):
        for r in range(1,5):
            t = p**r
            for m in range(1,min(t,6)+1):
                total = comb(sum(sizes)*t,m)
                subtotal = 0
                for taken in profiles(m,len(sizes)):
                    ways = prod(comb(c*t,d) for c,d in zip(sizes,taken))
                    assert val(Q(ways,total),p) == profile_valuation(sizes,taken,p,r)
                    count += 1
                    subtotal += ways
                assert subtotal == total
    assert profile_valuation((1,1),(1,1),2,1) == val(Q(4,6),2) == 1
    outside = law(1,2,3,2)[1]
    assert outside == Q(3,5) and val(outside,2) == 0
    assert 1 + val(Q(1*2*3,3*1*2),2) == 1
    try:
        profile_valuation((1,2),(1,2),2,1)
    except ValueError:
        pass
    else:
        raise AssertionError("out-of-range extrapolation accepted")
    print(count, "six-color valuations and the boundary checks passed.")


def boxes():
    prev = None
    for r in range(5):
        d = 3**r
        # Telescope MacMahon in the second side.
        box = prod(Q(comb(48*d+i-1,4*d),comb(4*d+i-1,4*d)) for i in range(1,d+1))
        assert box.denominator == 1
        if r == 0:
            assert box == 194580
        else:
            x = box-prev**3
            assert val(x/prev**3) == 4*r
            assert val(x) == 4*r+2*3**r
            print("Box level", r, "quotient and difference valuations", val(x/prev**3), val(x))
        prev = box


def circles():
    # Independent implementation of the fixed 165-bit construction in COLLATZ.md.
    den = abs(2**165-3**135)
    common, rem = divmod(den, lcm(3**27-2**33,3**45-2**55))
    assert not rem
    total, good = 0, set()
    for order in permutations(range(9),5):
        if order[0] != min(order):
            continue
        n, two = 0, 1
        for i in range(15):
            j = order[i%5]
            for bit in (("10" if i%3 == 0 else "01")+"1"*j+"0"+"1"*(8-j)):
                if bit == "1":
                    n = 3*n+two
                two *= 2
        g = gcd(n,den)
        assert g % common == 0
        extra = g % (5*common) == 0
        assert extra == all(x%2==0 for x in order)
        total += 1
        if extra:
            good.add(order)
    assert good == {(0,)+tail for tail in permutations((2,4,6,8))}
    assert len(good) == F(1,1) == 24 and total == 3024
    print("24 rooted ace orders among 3024 rotation classes, each tested by gcd.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    marked_checks()
    scaling()
    six_colors()
    boxes()
    circles()
    print("PASS")
