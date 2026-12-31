"""Recompute the viscosity study in a clean directory and check the ten tables."""

import argparse
import csv
import math
import os
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGES = ("pilot", "models", "direction", "confirm", "holdout", "plot")
TABLES = (
    "checks",
    "confirmed",
    "direction",
    "edges",
    "holdout",
    "holdout_precision",
    "pilot_scores",
    "pilot_subblocks",
    "tail_counts",
    "tail_ids",
)


def read(folder, name):
    with (folder / (name + ".csv")).open(newline="") as f:
        return list(csv.DictReader(f))


def check_ranks(folder):
    """Recount the hits from independently ordered lists of Gram indices."""
    ids = read(folder, "tail_ids")
    counts = read(folder, "tail_counts")
    holdout = read(folder, "holdout")
    for block in range(1, 5):
        rows = [r for r in ids if int(r["block"]) == block]
        assert [int(r["rank"]) for r in rows] == list(range(1, 41))
        for name in ("actual", "PC1", "absolute_imaginary", "OLS"):
            indices = {int(r[name]) for r in rows}
            assert len(indices) == 40
            assert min(indices) > (block - 1) * 250000 + 1
            assert max(indices) < block * 250000
        for k in (10, 20, 40):
            actual = {r["actual"] for r in rows[:k]}
            [summary] = [
                r for r in counts if (int(r["block"]), int(r["k"])) == (block, k)
            ]
            for name in ("PC1", "absolute_imaginary", "OLS"):
                hits = len(actual & {r[name] for r in rows[:k]})
                assert hits == int(summary[name]), (block, k, name)
                if block > 1 and k == 40:
                    [score] = [
                        r
                        for r in holdout
                        if int(r["block"]) == block and r["method"] == name
                    ]
                    assert hits == int(score["n_in_lowest40_raw"])
    print("Verified all 36 overlaps for k = 10, 20 and 40.")


def compare(folder, exact):
    for name in TABLES:
        ref = HERE / (name + ".csv")
        new = folder / ref.name
        if ref.read_bytes() == new.read_bytes():
            print(ref.name, "identical")
            continue
        if exact:
            raise ValueError(f"Byte mismatch in {ref.name}")
        with ref.open(newline="") as a, new.open(newline="") as b:
            for i, (old, fresh) in enumerate(
                zip(csv.reader(a), csv.reader(b), strict=True), 1
            ):
                for j, (left, right) in enumerate(zip(old, fresh, strict=True), 1):
                    if left == right:
                        continue
                    # Counts, IDs, headers and non-numeric fields must match exactly.
                    if i == 1 or left.isdigit() or not left or not right:
                        raise ValueError((ref.name, i, j, left, right))
                    if not math.isclose(
                        float(left), float(right), rel_tol=1e-7, abs_tol=1e-8
                    ):
                        raise ValueError((ref.name, i, j, left, right))
        print(ref.name, "matches within tolerance")


def run(folder, exact):
    env = dict(
        os.environ, OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MPLBACKEND="Agg"
    )
    for stage in STAGES:
        print("Running", stage, flush=True)
        subprocess.run(
            [sys.executable, "-B", HERE / f"{stage}.py"],
            cwd=folder,
            env=env,
            check=True,
        )
    check_ranks(folder)
    compare(folder, exact)
    print("All ten viscosity tables verified.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please enable Python assertions.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--exact", action="store_true", help="require byte-identical CSVs"
    )
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--check-only", action="store_true", help="only recount saved ranks"
    )
    modes.add_argument(
        "--out", type=Path, help="keep new tables, plot and arrays in a new directory"
    )
    args = parser.parse_args()
    if args.check_only:
        check_ranks(HERE)
    elif args.out:
        args.out.mkdir(parents=True, exist_ok=False)
        run(args.out.resolve(), args.exact)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            run(Path(tmp), args.exact)
