"""Consistency checks on the 'baseline load' column that need no generator beyond the recipe in
replay.py (seed 5489, generated = 8 + 0.3 * u, u = draws 2880-2975). Run `python replay.py`
first only if you want compare.csv refreshed; this script recomputes the stream itself."""
import csv
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "furnace_inputs.csv", encoding="utf-8")))
node = np.array([int(r["Time node"]) for r in rows])
text = [r["baseline load"] for r in rows]
pub = np.array([float(t) for t in text])
u = np.random.RandomState(5489).random_sample(2976)[2880:]
gen = 8 + 0.3 * u
d = pub - gen
TOL = 1e-12

exact = np.abs(d) < TOL
k = np.round(-d * 10).astype(int)
mult = ~exact & (np.abs(-d * 10 - k) < 1e-9) & (k > 0)
odd = ~exact & ~mult

print("1. Classification of the 96 published baseline-load values against 8 + 0.3*u (u = draws 2880-2975)")
print(f"   equal to the generated value to the printed digits: {exact.sum()}")
print(f"   generated value minus k x 0.1, k = 1..5 (all other digits equal): {mult.sum()}")
print(f"   other: {odd.sum()} (time node(s) {', '.join(map(str, node[odd]))})")

print("2. Size of the shift in the 'k x 0.1' group (published is always lower than generated)")
c = Counter(k[mult])
print("   " + ", ".join(f"k={i}: {c[i]} nodes" for i in sorted(c)))
print(f"   largest residual after adding k x 0.1 back: {np.max(np.abs(d[mult] + k[mult] / 10)):.1e}")
print(f"   published above generated anywhere: {bool((d > TOL).any())}")

print("3. Time node 3, the only shift that is not a multiple of 0.1")
i = 2
print(f"   published {text[i]}  generated {float(gen[i])!r}  difference {d[i]:.10f}")
print(f"   published = 7.8 + 10 x (generated - 8), i.e. the digits after 8.00 reappear after 7.8: {abs(pub[i] - (7.8 + 10 * (gen[i] - 8))) < 1e-12}")

print("4. Where the equal and shifted nodes lie")
print("   " + "".join("=" if e else "s" if m else "x" for e, m in zip(exact, mult)))
print("   ('=' equal, 's' shifted by k x 0.1, 'x' other; nodes 1-96 left to right)")
blk = slice(63, 72)
print(f"   time nodes 64-72 (sheet rows 65-73, the block the screen reported): {exact[blk].sum()} of 9 equal")
print(f"   nodes 1-63: {exact[:63].sum()} of 63 equal; nodes 73-96: {exact[72:].sum()} of 24 equal")

print("5. Ranges")
print(f"   generated: {gen.min():.4f} to {gen.max():.4f} (recipe range 8 to 8.3)")
print(f"   published: {pub.min():.4f} to {pub.max():.4f}; published below 8: {(pub < 8).sum()} nodes")
print(f"   published mean {pub.mean():.4f} MW, SD {pub.std(ddof=1):.4f} MW")
print(f"   draws used: stream positions 2880-2975; the screen's block starts at position 2943 = node 64")

print("6. Summary compared with the paper's text")
print(f"   the paper says the baseline is 'hovering around 8 MW'; published mean {pub.mean():.3f} MW, generated mean {gen.mean():.3f} MW")
print("   Table 3: nominal 7.65 MW, minimum 6.33 MW, peak 10.17 MW; "
      f"published baseline {pub.min():.3f} to {pub.max():.3f} MW")
