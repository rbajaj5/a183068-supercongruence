"""Check the finite L14497 example in COLLATZ.md with exact integers."""

from collections import Counter
from itertools import permutations
from math import gcd, lcm


def numerator(word):
    """Read the binary word in orbit order."""
    value = 0
    for index, bit in enumerate(word):
        if bit == "1":
            value = 3 * value + 2**index
    return value


def residue_counts(length, ones, modulus):
    """Compute the weighted path counts in (I-W)^(-1) by length."""
    half = pow(2, -1, modulus)
    paths = Counter({(0, 0): 1})
    for _ in range(length):
        new = Counter()
        for (j, t), count in paths.items():
            new[j, t * half % modulus] += count
            new[j + 1, (3 * t + 1) * half % modulus] += count
        paths = new
    # Undo the state's normalization by the current power of two.
    return [paths[ones, h * pow(half, length, modulus) % modulus]
            for h in range(modulus)]


def main():
    """Compare the residue test to the full gcd for every rotation class."""
    blocks = ["1" * i + "0" + "1" * (8 - i) for i in range(9)]
    nums = {block: numerator(block) for block in blocks}
    residues = [nums[v] % 5 for v in blocks]
    assert residues == [((-1)**i - 1) % 5 for i in range(9)]
    counts = residue_counts(9, 8, 5)
    assert counts == [residues.count(h) for h in range(5)] == [5, 0, 0, 4, 0]

    x, y = 3**9, 2**11
    abs_d = x**15 - y**15
    r = lcm(x**3 - y**3, x**5 - y**5)
    m, remainder = divmod(abs_d, r)
    assert remainder == 0 and r % 5 == 0

    total = extra_five = maximal = 0
    for v in permutations(blocks, 5):
        if v[0] != min(v):  # One representative of each cyclic ordering.
            continue
        word = "".join(("10" if i % 3 == 0 else "01") + v[i % 5]
                       for i in range(15))
        n = numerator(word)
        full = gcd(n, abs_d)
        assert full % m == 0
        residue_sum = sum(nums[block] for block in v) % 5
        assert (n // m) % 5 == 3 * residue_sum % 5
        assert (full % (5 * m) == 0) == (residue_sum == 0)
        total += 1
        extra_five += full % (5 * m) == 0
        maximal += abs_d // full == r

    assert (total, extra_five, maximal) == (3024, 24, 2969)
    print(f"Numerator counts modulo 5: {counts}")
    print(f"{total} classes, {extra_five} cancel another 5, {maximal} have q = R")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the checks.")
    main()
