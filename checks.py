"""Consistency checks on the three supplementary files that need no random-number generator.

Needs the files in data/ (python fetch_data.py) and scipy to read them.
"""
import sys
from pathlib import Path

import numpy as np
import scipy.io
from numpy.lib.stride_tricks import sliding_window_view

HERE = Path(__file__).resolve().parent
FILES = {"A": "pone.0315322.s001.mat", "D": "pone.0315322.s002.mat", "F": "pone.0315322.s003.mat"}
TABLE4_TEMP = {"A": "2 ~ 8", "D": "0 ~ -5", "F": "<=-18"}
BLOCKS = ["columns 1-30", "columns 31-60", "columns 61-90", "columns 91-120", "columns 121-150"]

if not all((HERE / "data" / f).exists() for f in FILES.values()):
    sys.exit("data/*.mat not found: run python fetch_data.py first")
mats = {v: scipy.io.loadmat(HERE / "data" / f) for v, f in FILES.items()}
D = {v: m["data"] for v, m in mats.items()}

print("1. Contents and size of the files")
for v, m in mats.items():
    names = [k for k in m if not k.startswith("__")]
    print(f"   vehicle {v} ({FILES[v]}): variables {names}, data {D[v].shape[0]} rows x {D[v].shape[1]} columns")
print("   No variable holds labels, anomaly flags or timestamps.")
print(f"   Table 4: 5K instances per vehicle; text: 40 bits per value, 30 Mbits per carriage.")
print(f"   150 x 5,000 x 40 = {150 * 5000 * 40:,} bits; the files' 150 x 10,000 x 40 = {150 * 10000 * 40:,} bits.")

print("\n2. Range of each 30-column block (min, max over all its cells)")
for v in D:
    parts = [f"{D[v][:, 30 * k:30 * k + 30].min():.4f} to {D[v][:, 30 * k:30 * k + 30].max():.4f}" for k in range(5)]
    print(f"   vehicle {v}: " + "; ".join(f"{b}: {p}" for b, p in zip(BLOCKS, parts)))
for v in D:
    print(f"   vehicle {v}: Table 4 temperature {TABLE4_TEMP[v]} degC; columns 1-30 span "
          f"{D[v][:, :30].min():.4f} to {D[v][:, :30].max():.4f}")
t = D["F"][:, :30]
print(f"   vehicle F, columns 1-30: {(t > -18).sum():,} of {t.size:,} cells ({100 * (t > -18).mean():.1f}%) are above -18; "
      f"column 1: {(t[:, 0] > -18).sum():,} of {t.shape[0]:,} ({100 * (t[:, 0] > -18).mean():.1f}%)")

print("\n3. The three vehicles' files hold the same numbers")
n = D["A"][:, 60:].size
print(f"   columns 61-150: A = D in {int((D['A'][:, 60:] == D['D'][:, 60:]).sum()):,} of {n:,} cells; "
      f"A = F in {int((D['A'][:, 60:] == D['F'][:, 60:]).sum()):,} of {n:,} cells")
scaled = {"A": [(D["A"][:, :30] - 2) / 6, (D["A"][:, 30:60] - 60) / 35],
          "D": [(D["D"][:, :30] + 5) / 5, (D["D"][:, 30:60] - 70) / 28],
          "F": [(D["F"][:, :30] + 25) / 10, (D["F"][:, 30:60] - 70) / 25]}
for k, b in enumerate(BLOCKS[:2]):
    d1 = np.abs(scaled["A"][k] - scaled["D"][k]).max()
    d2 = np.abs(scaled["A"][k] - scaled["F"][k]).max()
    print(f"   {b}: rescaled to 0-1 by each file's own range, A and D differ by at most {d1:.1e}, A and F by at most {d2:.1e}")

print("\n4. No time correlation within a sensor's column (lag-1 autocorrelation of each column of vehicle A;")
print("   the other two files are the same numbers rescaled, so their columns give the same values)")
ac = np.array([np.corrcoef(D["A"][:-1, j], D["A"][1:, j])[0, 1] for j in range(150)])
print(f"   150 columns: lag-1 autocorrelation from {ac.min():.4f} to {ac.max():.4f}, mean {ac.mean():.4f}")

print("\n5. No correlation between a node's columns in different blocks (vehicle A: column j with j+30, j+60, j+90, j+120)")
rs = np.array([np.corrcoef(D["A"][:, 30 * a + j], D["A"][:, 30 * b + j])[0, 1]
               for j in range(30) for a in range(5) for b in range(a + 1, 5)])
print(f"   {len(rs)} column pairs: r from {rs.min():.4f} to {rs.max():.4f}; largest |r| {np.abs(rs).max():.4f}")

print("\n6. Table 6 (variance of the data stream for sliding windows of different length)")
print("   Table 6, window 10 / 200 / 400: temperature 6.12 / 4.38 / 4.37, CO2 5.54 / 4.17 / 4.18, "
      "O2 3.57 / 2.19 / 2.18, humidity 6.14 / 5.37 / 5.34, pressure 4.97 / 4.70 / 4.66")
for v in D:
    parts = []
    for k in range(5):
        x = D[v][:, 30 * k]
        vals = [sliding_window_view(x, w).var(axis=1, ddof=1).mean() for w in (10, 200, 400)]
        parts.append(f"col{30 * k + 1}: " + " / ".join(f"{s:.2f}" for s in vals))
    print(f"   vehicle {v}, mean sliding-window variance, window 10 / 200 / 400: " + "; ".join(parts))
print("   Uniform values on (lo, hi) have variance (hi - lo)^2 / 12 at every window length: "
      + ", ".join(f"{(hi - lo) ** 2 / 12:.2f}" for lo, hi in [(2, 8), (-5, 0), (-25, -15), (60, 95), (70, 98), (70, 95), (80, 120), (0, 2), (18, 22)]))

print("\n7. File headers")
for v, f in FILES.items():
    print(f"   {f}: {(HERE / 'data' / f).read_bytes()[:116].decode('ascii').rstrip()}")
