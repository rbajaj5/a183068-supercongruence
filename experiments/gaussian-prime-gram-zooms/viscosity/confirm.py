"""Independent, mpmath-only check of the training edge, near-zero signs and
the five lowest pilot viscosities per block, evaluated at 40 decimal digits.
The rows are selected by the pilot, not an exhaustive high-precision search.
"""

import csv

import mpmath as mp

mp.mp.dps = 40
low = [
    8569,
    45924,
    64256,
    39324,
    96237,
    337916,
    306305,
    297141,
    481435,
    250292,
    730119,
    543971,
    612619,
    602270,
    691658,
]
near = [368382, 126085, 208678, 97280, 456836]
edges = [249999, 250000, 250001, 499999, 500000, 500001, 749999, 750000, 750001]


def row(n):
    t = mp.grampoint(n)
    z = mp.siegelz(t)
    zd = mp.siegelz(t, derivative=1)
    g = (-1) ** n * z
    left = (-1) ** (n - 1) * mp.siegelz(mp.grampoint(n - 1))
    right = (-1) ** (n + 1) * mp.siegelz(mp.grampoint(n + 1))
    isolated = left > 0 and g < 0 and right > 0
    assert n not in low or isolated
    nums = [mp.nstr(v, 29) for v in [t, z, zd, abs(zd / z), left, g, right]]
    return [n, *nums, isolated]


with open("confirmed.csv", "w") as f:
    writer = csv.writer(f)
    writer.writerow(
        [
            "index",
            "gram",
            "Z",
            "Zprime",
            "viscosity",
            "signed_left",
            "signed_center",
            "signed_right",
            "isolated_bad",
        ]
    )
    for n in edges + low + near:
        result = row(n)
        writer.writerow(result)
        f.flush()
        print(n, result[4], result[-1])
