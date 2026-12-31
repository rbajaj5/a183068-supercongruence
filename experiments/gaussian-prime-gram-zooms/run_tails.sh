#!/usr/bin/env bash
# Run from this experiment folder after bash run.sh has built all arrays.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
CXX=${CXX:-g++}
if [[ ! -f base.npz || ! -f gramE.bin.int || ! -f nexttimeP.bin.rot || ! -x ./rotate ]]; then
  echo 'Run bash run.sh first and keep its intermediate files.' >&2
  exit 1
fi
python3 test_tails.py
python3 recurrent_tails.py
python3 angular_tails.py
python3 precision.py
"$CXX" -O3 -std=c++17 -fopenmp inverse_all.cpp -o inverse_all
./inverse_all > inverse_all.csv
python3 tail_sensitivity.py
python3 check_tail_outputs.py
python3 plot_tails.py
