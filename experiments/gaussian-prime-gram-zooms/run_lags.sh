#!/usr/bin/env bash
# Default: start from the supplied integer histograms. Rebuild with --from-clouds.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
case "${1:-}" in
    --from-clouds) python3 lag_inputs.py ;;
    '') ;;
    *) echo "Usage: bash run_lags.sh [--from-clouds]" >&2; exit 2 ;;
esac
python3 test_lag_factors.py
python3 lag_recovery.py
python3 lag_scan.py
python3 check_lag_tables.py
python3 lag_paths.py
