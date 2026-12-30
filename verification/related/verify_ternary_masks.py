"""Run both exhaustive searches and cross-check every computed residue.

Python 3.9+, GCC with C++17 and 128-bit integer support. No input datasets.
OMP_NUM_THREADS defaults to 4. Use --serial to build without OpenMP.
"""
import argparse
import csv
import io
from itertools import product
import os
from pathlib import Path
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
Q = 3**9


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def execute(stem, tmp, flags=(), args=()):
    exe = tmp / stem
    subprocess.run([os.environ.get("CXX", "g++"), "-std=c++17", "-O3",
                    "-Wall", "-Wextra", *flags, str(HERE / (stem + ".cpp")),
                    "-o", str(exe)], check=True)
    return subprocess.check_output([str(exe), *args], text=True)


def check_fourier():
    # Exact ternary character sums using 1 + omega + omega^2 = 0.
    digits = list(product(range(3), repeat=3))
    g = [(0, 0, 1, 3)[x.count(0)] for x in digits]
    for xi in digits:
        coefficients = [0, 0, 0]
        for x, value in zip(digits, g):
            k = sum(a*b for a, b in zip(x, xi)) % 3
            coefficients[k] += value
        a, b, c = coefficients
        require(b == c and a - b == 3*xi.count(0), "axis transform")
    # Check the padded convolution kernel on every pair of grid points.
    kernel = {(0, 0, 0): 52}
    for v in digits[1:]:
        kernel[v] = 1
        kernel[tuple(-t % 5 for t in v)] = 1
    for x in digits:
        for y in digits:
            if x == y:
                continue
            difference = tuple((a-b) % 5 for a, b in zip(x, y))
            comparable = all(a<=b for a, b in zip(x, y)) or all(
                a>=b for a, b in zip(x, y))
            require(kernel.get(difference, 0) == int(comparable), "padded difference")
    # No affine center for either extra unit-seed mask.
    for m in [12052722, 64449493]:
        cells = {x for i, x in enumerate(digits) if (m >> i) & 1}
        for c in digits:
            reflected = {tuple((2*a-b) % 3 for a, b in zip(c, x)) for x in cells}
            require(reflected != cells, "unexpected affine center")


def compare(primary, secondary):
    a = list(csv.reader(io.StringIO(primary)))
    b = list(csv.reader(io.StringIO(secondary)))
    require(a[0] == b[0][:-1] and len(a) == len(b) == 12543, "schema or row count")
    kept = [a[0]]
    last = -1
    for x, y in zip(a[1:], b[1:]):
        m = int(x[0])
        require(m > last and x[:3] == y[:3], f"wrong row at {m}")
        last = m
        for value, residue in zip(x[3:], y[3:-1]):
            require((int(value) % Q if value else -1) == int(residue),
                    f"residue mismatch at {m}")
        if x[4] or x[6]:
            kept.append(x)
    saved = (HERE / "ternary_masks.csv").read_text(encoding="utf-8")
    rebuilt = "".join(",".join(row) + "\n" for row in kept)
    require(len(kept)==171 and rebuilt == saved, "compact CSV mismatch")
    print("All 12,542 representatives agree. Verified 170 compact CSV rows.")


if __name__ == "__main__":
    check_fourier()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--serial", action="store_true")
    args = parser.parse_args()
    os.environ.setdefault("OMP_NUM_THREADS", "4")
    with tempfile.TemporaryDirectory() as directory:
        tmp = Path(directory)
        first = execute("ternary_masks", tmp, args=["--all"])
        second = execute("ternary_mask_audit", tmp, [] if args.serial else ["-fopenmp"])
        compare(first, second)
