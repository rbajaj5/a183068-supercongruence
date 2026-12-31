#!/usr/bin/env bash
# The CM checks also run separately without the grid data.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
python3 verify_cm.py
python3 euler_check.py
"${CXX:-g++}" -std=c++17 -O3 -ffp-contract=off -fopenmp alternation.cpp -o alternation
./alternation
python3 angular_family.py
python3 check_angular.py
python3 plot_angular.py
python3 angular_noise.py
python3 test_angular_noise.py
python3 small_deviation.py
python3 check_small.py
python3 local_det.py
python3 check_local.py
python3 local_controls.py
python3 plot_local.py
python3 ene_check.py
