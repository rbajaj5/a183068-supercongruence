"""Reproduce the eñe and shtuka comparison, optionally including numerical tables."""

from argparse import ArgumentParser
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
GRAM = ROOT / "experiments" / "gaussian-prime-gram-zooms"
CORE = (
    "check_repository_integrity.py",
    "check_system_map.py",
    "verify_ene_shtukas.py",
    "verify_a183068.py",
    "related/verify_jacobian_euler_orbit_bridge.py",
    "related/verify_arithmetic_frobenius_packet_framework.py",
    "related/verify_crystalline_locus_support_bridge.py",
    "related/verify_rectangular_fourth_power.py",
    "related/verify_rectangular_boxes_at_3.py",
    "related/verify_box_tripling_comparisons.py",
)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--tables", action="store_true",
                        help="also check the numerical Gram lag tables")
    args = parser.parse_args()
    if not __debug__:
        parser.error("run with assertions enabled")
    jobs = [(ROOT, ROOT / "verification" / name) for name in CORE]
    jobs.extend((GRAM, GRAM / name) for name in ("ene_check.py", "test_lag_factors.py"))
    if args.tables:
        jobs.append((GRAM, GRAM / "check_lag_tables.py"))
    for cwd, path in jobs:
        print(f"\n=== {path.relative_to(ROOT)} ===", flush=True)
        subprocess.run([sys.executable, "-B", str(path)], cwd=cwd, check=True)
    print(f"\nAll {len(jobs)} comparison programs passed.")


if __name__ == "__main__":
    main()
