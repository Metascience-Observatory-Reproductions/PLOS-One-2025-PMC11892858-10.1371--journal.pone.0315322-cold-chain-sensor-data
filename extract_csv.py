"""Transcribe rows 1-200 of every column of the three supplementary files into the repo's CSV.

Reads data/pone.0315322.s00N.mat (run fetch_data.py first) and writes each cell as repr(float),
the exact double stored in the file. Column colJ is MATLAB's data(:,J).
"""
import csv
from pathlib import Path

import scipy.io

HERE = Path(__file__).resolve().parent
OUT = HERE / "PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.csv"
FILES = [("s001", "A"), ("s002", "D"), ("s003", "F")]
ROWS = 200

with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["file", "vehicle", "row"] + [f"col{j}" for j in range(1, 151)])
    for fid, vehicle in FILES:
        data = scipy.io.loadmat(HERE / "data" / f"pone.0315322.{fid}.mat")["data"]
        for i in range(ROWS):
            w.writerow([f"pone.0315322.{fid}.mat", vehicle, i + 1] + [repr(float(v)) for v in data[i]])
print(f"wrote {OUT.name}: 3 files x {ROWS} rows x 150 columns")
