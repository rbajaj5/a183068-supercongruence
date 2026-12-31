#!/usr/bin/env bash
# Keep generated inputs from run.sh and run_tails.sh in this directory.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
CXX=${CXX:-g++}
flags=(-O3 -std=c++17 -ffp-contract=off -fopenmp -march=native)
if [[ ! -f gramE.bin.prec || ! -f grid-id.bin || ! -f labels.so || ! -f orbits.npz ]]; then
  echo 'Run bash run.sh and bash run_tails.sh first. Keep their intermediate files.' >&2
  exit 1
fi
"$CXX" "${flags[@]}" -shared -fPIC ising_hist.cpp -o ising_hist.so
"$CXX" "${flags[@]}" ising_coarse.cpp -o ising_coarse
"$CXX" "${flags[@]}" ising_rotate.cpp -o ising_rotate
"$CXX" -O3 -std=c++17 -ffp-contract=off -fopenmp third.cpp -o third
python3 test_ising.py
./ising_coarse > ising_coarse.csv
python3 ising_data.py
./ising_rotate
python3 ising.py
python3 allocation.py
./third
python3 holdout.py
python3 check_ising.py
python3 plot_ising.py
