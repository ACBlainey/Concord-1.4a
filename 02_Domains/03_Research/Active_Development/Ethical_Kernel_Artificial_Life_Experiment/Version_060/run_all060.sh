#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
python -m unittest discover -q > logs/tests.log 2>&1
workers="${WORKERS:-8}"
cat jobs.txt | xargs -P "$workers" -n 3 bash -c '
  set -euo pipefail
  s=$0; a=$1; p=$2
  d=comparison_${s}_0${a}_${p}
  python compare060.py --scale "$s" --amplitude "$a" --policy "$p" --out "$d" > "logs/$d.log" 2>&1
  tar -czf "$d/trajectories.tar.gz.tmp" --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner -C "$d" episodes.csv.gz facilities.csv.gz phase_trajectories.csv.gz founders.csv.gz lifetimes.csv.gz population_trajectories.csv.gz renewal_trajectories.csv.gz timeseries.csv.gz windows.csv.gz
  mv "$d/trajectories.tar.gz.tmp" "$d/trajectories.tar.gz"
'
cat logs/comparison*.log > logs/runs.log
python verify_bundles060.py > logs/bundles.log
python analyse060.py > logs/analysis.log 2>&1
