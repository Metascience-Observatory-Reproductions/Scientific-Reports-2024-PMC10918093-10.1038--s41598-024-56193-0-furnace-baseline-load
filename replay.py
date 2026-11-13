"""Regenerate the 'baseline load' column of the supplementary workbook with NumPy and compare it.

The column is 96 values for 15-minute time nodes. Recipe:

    np.random.seed(5489)
    stream = np.random.random_sample(2976)
    generated = 8 + 0.3 * stream[2880:2976]          # one value per time node

Published value = generated value for 58 of the 96 time nodes, to every printed digit (the
claimed cells below). For 38 other nodes the published value is the generated value lowered
by a multiple of 0.1 (or, node 3, by 0.1165307...); those are reported but not claimed.

Writes compare.csv (published, generated, diff = published - generated). Exits non-zero unless
every claimed cell equals the published value at its printed precision.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
COL = "baseline load"
# time nodes whose published value equals the generated one (rows 2-97 of the sheet = node + 1)
CLAIMED = [1, 2, 4, 5, 7, 10, 12, 13, 15, 16, 18, 19, 21, 23, 27, 28, 29, 31, 33, 34, 36, 37,
           39, 41, 44, 46, 47, 49, 51, 52, 54, 56, 57, 59, 61, 62, 64, 65, 66, 67, 68, 69, 70,
           71, 72, 74, 76, 77, 79, 80, 81, 83, 85, 88, 90, 93, 94, 96]

rows = list(csv.DictReader(open(HERE / "furnace_inputs.csv", encoding="utf-8")))
stream = np.random.RandomState(5489).random_sample(2976)     # MATLAB rng('default'); rand
generated = 8 + 0.3 * stream[2880:2976]

out, ok, shifted, other = [], 0, 0, 0
for r, g in zip(rows, generated):
    node, text = int(r["Time node"]), r[COL]
    pub = float(text)
    decimals = len(text.split(".")[1])
    tol = 0.5 * 10.0 ** -decimals + 4 * np.spacing(8.0)       # half the last printed digit + 4 float spacings
    d = pub - float(g)
    claimed = node in CLAIMED
    exact = abs(d) <= tol
    if claimed and exact:
        ok += 1
    elif exact:
        print(f"unexpected extra match at time node {node}")
        ok -= 1000
    elif abs(d * 10 - round(d * 10)) < 1e-8:
        shifted += 1
    else:
        other += 1
    out.append({"sheet_row": node + 1, "Time node": node, f"{COL}_published": text,
                f"{COL}_generated": repr(float(g)), f"{COL}_diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"{len(rows)} time nodes: {len(CLAIMED)} equal the generated value; {shifted} differ by a "
      f"multiple of 0.1 (not claimed); {other} differ otherwise (not claimed)")
print(f"\n{ok} of {len(CLAIMED)} claimed cells reproduced.")
sys.exit(0 if ok == len(CLAIMED) else 1)
