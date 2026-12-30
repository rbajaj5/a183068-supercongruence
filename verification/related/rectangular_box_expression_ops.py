"""Transport multisets of integral roots by elementary operations.

Polynomials are monic with coefficients in ascending order modulo p**precision.
Each operand is sampled independently, including repeated operands.
"""
from fractions import Fraction
from itertools import pairwise
from math import prod

from rectangular_box_coefficients import determinant


def _series(op, p, precision, modulus):
    """Coefficients from degree 1 up for the two normalized series."""
    # Both coefficients have valuation >= j-1, including at p=2.
    # Reduce the rational number before inverting its unit denominator.
    power = factorial = 1
    for j in range(1, precision + 1):
        factorial *= j
        c = Fraction(power, factorial if op == "exp" else j)
        yield c.numerator * pow(c.denominator, -1, modulus) % modulus
        power *= p*p if op == "exp" else -p*p


def _affine(poly, a, b, modulus):
    """Roots a*x+b via a^d P((T-b)/a), valid even for nonunit or zero a."""
    result = [1]
    power = 1
    for c in reversed(poly[:-1]):
        power = power * a % modulus
        result = [(x - b*y) % modulus
                  for x, y in zip([0] + result, result + [0])]
        result[0] = (result[0] + c*power) % modulus
    return tuple(result)


def _companion(poly, size, stride):
    """Multiply by one variable in the tensor product of monic quotients."""
    degree = len(poly) - 1
    matrix = [[0]*size for _ in range(size)]
    for col in range(size):
        j = (col // stride) % degree
        if j + 1 < degree:
            matrix[col + stride][col] = 1
        else:
            for i, c in enumerate(poly[:-1]):
                matrix[col + (i-j)*stride][col] = -c
    return matrix


def _multiply(left, right, modulus):
    columns = list(zip(*right))
    return [[sum(x*y for x, y in zip(row, col)) % modulus
             for col in columns] for row in left]


def _monic_determinant(matrices, modulus):
    """det(T^k I + sum_i M_i T^i) for k matrices in ascending order."""
    size = len(matrices[0])
    degree = size * len(matrices)
    # Fix one integer lift throughout. Reducing the samples modulo p^n
    # before interpolation would lose precision in the factorial divisions.
    values = []
    for t in range(degree + 1):
        rows = [[int(i == j) for j in range(size)] for i in range(size)]
        for matrix in reversed(matrices):
            rows = [[t*x + y for x, y in zip(row, add)]
                    for row, add in zip(rows, matrix)]
        values.append(determinant(rows))

    result = [0] * (degree + 1)
    falling = [1]
    factorial = 1
    for j in range(degree + 1):
        scale, remainder = divmod(values[0], factorial)
        if remainder:
            raise ArithmeticError("nonintegral Newton coefficient")
        for i, c in enumerate(falling):
            result[i] = (result[i] + scale*c) % modulus
        values = [b - a for a, b in pairwise(values)]
        factorial *= j + 1
        falling = [(x - j*y) % modulus
                   for x, y in zip([0] + falling, falling + [0])]
    return tuple(result)


def combine(op, polys, p, precision):
    """Return the monic polynomial of all output values with multiplicity.

    Binary operations are +, - and *. Unary exp and log mean
    (exp(p^2 y)-1)/p^2 and log(1+p^2 y)/p^2. For root, the k inputs
    specify the coefficients below the leading term of a monic polynomial
    of degree k, starting with the constant. The polynomial (1,) is empty.
    """
    if p < 2 or precision < 1:
        raise ValueError("expected a prime and positive precision")
    if op in ("+", "-", "*"):
        if len(polys) != 2:
            raise ValueError("binary operation requires two operands")
    elif op in ("exp", "log"):
        if len(polys) != 1:
            raise ValueError("unary operation requires one operand")
    elif op == "root":
        if len(polys) < 2:
            raise ValueError("a root node requires at least two coefficients")
    else:
        raise ValueError("unknown operation")
    modulus = p**precision
    polys = [tuple(c % modulus for c in poly) for poly in polys]
    if any(not poly or poly[-1] != 1 for poly in polys):
        raise ValueError("monic input polynomials required")
    if any(len(poly) == 1 for poly in polys):
        return (1,)

    if op in ("+", "-", "*"):
        left, right = polys
        if len(left) == 2 or len(right) == 2:
            scalar_left = len(left) == 2
            scalar, other = (left, right) if scalar_left else (right, left)
            x = -scalar[0]
            if op == "*":
                return _affine(other, x, 0, modulus)
            if op == "-":
                a, b = (-1, x) if scalar_left else (1, -x)
                return _affine(other, a, b, modulus)
            return _affine(other, 1, x, modulus)
    elif op == "root":
        if all(len(poly) == 2 for poly in polys):
            return tuple(-poly[0] % modulus for poly in polys) + (1,)
    else:
        coefficients = list(_series(op, p, precision, modulus))
        if len(polys[0]) == 2:
            x = -polys[0][0]
            value = 0
            for c in reversed(coefficients):
                value = x * (value + c) % modulus
            return (-value % modulus, 1)

    size = prod(len(poly)-1 for poly in polys)
    matrices = []
    stride = 1
    for poly in polys:
        matrices.append(_companion(poly, size, stride))
        stride *= len(poly)-1
    if op == "root":
        return _monic_determinant(matrices, modulus)
    if op in ("+", "-"):
        sign = 1 if op == "+" else -1
        value = [[(x + sign*y) % modulus for x, y in zip(a, b)]
                 for a, b in zip(*matrices)]
    elif op == "*":
        value = _multiply(*matrices, modulus)
    else:
        value = [[0]*size for _ in range(size)]
        for c in reversed(coefficients):
            for i in range(size):
                value[i][i] += c
            value = _multiply(matrices[0], value, modulus)
    negative = [[-x for x in row] for row in value]
    return _monic_determinant([negative], modulus)
