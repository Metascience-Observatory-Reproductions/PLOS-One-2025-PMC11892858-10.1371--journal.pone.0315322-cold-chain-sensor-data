"""Regenerate the three supplementary data files of Xie et al. (PLOS One 2025, e0315322) and
compare them with the published values.

Recipe: MATLAB's default generator (Mersenne Twister, seed 5489), one rand(10000, 150) matrix,
filled column by column. NumPy's legacy RandomState(5489).random_sample() gives the same doubles.
Each vehicle's file is that same matrix, with each block of 30 columns mapped as lo + (hi - lo) * u.

1. Compares every cell of the committed transcription (rows 1-200 of all 150 columns of each
   file) and writes compare.csv (published, generated, diff for every cell).
2. If the three .mat files are in data/ (python fetch_data.py), also compares every cell of them
   (scipy needed for that part only).
Exits non-zero on any mismatch.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV = HERE / "PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.csv"

ROWS, COLS = 10000, 150
# (lo, hi) for columns 1-30, 31-60, 61-90, 91-120 and 121-150 of each vehicle's file
RANGES = {
    "A": [(2, 8), (60, 95), (80, 120), (0, 2), (18, 22)],     # S1 coldChainDataA, pone.0315322.s001.mat
    "D": [(-5, 0), (70, 98), (80, 120), (0, 2), (18, 22)],    # S2 coldChainDataD, pone.0315322.s002.mat
    "F": [(-25, -15), (70, 95), (80, 120), (0, 2), (18, 22)], # S3 coldChainDataF, pone.0315322.s003.mat
}
FILE = {"A": "pone.0315322.s001.mat", "D": "pone.0315322.s002.mat", "F": "pone.0315322.s003.mat"}

# MATLAB: rng('default'); u = rand(10000, 150);   (MATLAB fills a matrix column by column)
u = np.random.RandomState(5489).random_sample(ROWS * COLS).reshape((ROWS, COLS), order="F")

GEN = {}
for vehicle, ranges in RANGES.items():
    g = np.empty((ROWS, COLS))
    for k, (lo, hi) in enumerate(ranges):
        g[:, 30 * k:30 * k + 30] = lo + (hi - lo) * u[:, 30 * k:30 * k + 30]
    GEN[vehicle] = g

# 1. the committed transcription -> compare.csv
rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
header = ["file", "vehicle", "row"]
for j in range(1, COLS + 1):
    header += [f"col{j}_published", f"col{j}_generated", f"col{j}_diff"]
n_ok = n_all = 0
per_vehicle = {}
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(header)
    for r in rows:
        v, i = r["vehicle"], int(r["row"]) - 1
        out = [r["file"], v, r["row"]]
        for j in range(COLS):
            pub = float(r[f"col{j + 1}"])
            gen = float(GEN[v][i, j])
            d = pub - gen
            out += [r[f"col{j + 1}"], repr(gen), "0" if d == 0 else f"{d:.2e}"]
            ok = pub == gen
            n_ok += ok
            n_all += 1
            k = per_vehicle.setdefault(v, [0, 0])
            k[0] += ok
            k[1] += 1
        w.writerow(out)
for v, (k_ok, k_n) in per_vehicle.items():
    print(f"vehicle {v} ({FILE[v]}), transcribed rows 1-200: {k_ok} of {k_n} cells identical")
summary = f"{n_ok} of {n_all} transcribed cells reproduced exactly (rows 1-200 of all 150 columns of the three files)."

# 2. the full files, if downloaded
have = [(HERE / "data" / FILE[v]).exists() for v in RANGES]
if all(have):
    import scipy.io
    f_ok = f_all = 0
    for v in RANGES:
        data = scipy.io.loadmat(HERE / "data" / FILE[v])["data"]
        same = int((data == GEN[v]).sum())
        print(f"vehicle {v}, data/{FILE[v]} ({data.shape[0]} x {data.shape[1]}): {same} of {data.size} cells identical")
        f_ok += same
        f_all += data.size
    print(summary)
    summary = f"{f_ok} of {f_all} cells of the three published files reproduced exactly."
    n_ok, n_all = n_ok + f_ok, n_all + f_all
else:
    print("(data/*.mat not found: run python fetch_data.py to check every cell of the three files)")
print()
print(summary)
sys.exit(0 if n_ok == n_all else 1)
