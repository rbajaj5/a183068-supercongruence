#!/usr/bin/env bash
# Recompute the figures and tables on little-endian Linux with g++ and OpenMP.
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
CXX=${CXX:-g++}
flags=(-O3 -std=c++17 -march=native -ffp-contract=off -fopenmp)
"$CXX" "${flags[@]}" sweep.cpp -o sweep
"$CXX" "${flags[@]}" rotate.cpp -o rotate
"$CXX" "${flags[@]}" -shared -fPIC labels.cpp -o labels.so
"$CXX" "${flags[@]}" continuum.cpp -o continuum
python3 clouds.py | tee checks.txt
inputs=(gramE.bin gramP.bin timeE.bin timeP.bin laterE.bin laterP.bin nexttimeE.bin nexttimeP.bin)
./sweep "${inputs[@]}" > extrema.csv &
pid=$!
./rotate "${inputs[@]}"
wait "$pid"
python3 grids.py
./continuum "${inputs[@]}"
python3 check_integration.py | tee inverse.log
python3 grids.py --integrated
python3 orbits.py
python3 angles.py | tee angle.log
python3 report.py | tee report.log
python3 plot.py
