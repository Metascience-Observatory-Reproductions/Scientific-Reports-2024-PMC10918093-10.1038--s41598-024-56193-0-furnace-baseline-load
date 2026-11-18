# Reproducing data in "Data-driven assisted real-time optimal control strategy of submerged arc furnace via intelligent energy terminals considering large-scale renewable energy utilization" with a random number generator

**Summary**

- In the paper's supplementary workbook, the "baseline load" column (96 values, one per 15-minute time node) is, for **58 of 96 values**, equal to `8 + 0.3 * u`, where `u` are consecutive draws of `np.random.seed(5489); np.random.random_sample()`. The values carry 13-14 decimals and match to every printed digit.
- A further 37 values equal the generated value lowered by 0.1, 0.2, 0.3, 0.4 or 0.5, with all other digits identical, and one (time node 3) differs by 0.1165. These 38 are **not** counted as reproduced; see "Not explained".
- The paper calls this column the "power baseline used for optimization" and shows it in Figs. 10 and 12. It does not say the values were simulated or random, or how they were obtained.
- The published values range from 7.714 to 8.296 MW; the generator alone gives 8.001 to 8.296 MW. Fig. 12's vertical axis runs from 7.7 to 8.3.

## Paper

Zheng B., Pan M., Liu Q., Xu X., Liu C., Wang X., Chu W., Tian S., Yuan J., Xu Y., Xu Z., Li Y.
"Data-driven assisted real-time optimal control strategy of submerged arc furnace via intelligent
energy terminals considering large-scale renewable energy utilization." *Scientific Reports*
2024; 14: 5582. [doi:10.1038/s41598-024-56193-0](https://doi.org/10.1038/s41598-024-56193-0) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC10918093).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The supplementary file `41598_2024_56193_MOESM1_ESM.xlsx` (one sheet, 96 rows) has the columns
"Time node", "PV", "Wind", "Sum of PV&Wind" (a formula, `=B+C`) and "baseline load".
`furnace_inputs.csv` is a transcription of it, with the sum column written out as numbers. The
article refers to the file only as "Supplementary Information", and its Data availability
statement says "All data is available upon request."

What the paper says about these quantities (case study, "Results of the proposed planning model"):

- "At the same time, Fig. 10 shows the output curve of the distributed PV system, the wind energy
  absorption curve and the base load curve of the furnace." Fig. 10's caption: "Distributed PV
  system output curve, wind power absorption curve, and furnace baseline load curve."
- "The simulated selling price of electricity in this study varies over time, as illustrated in
  Fig. 11, fluctuating between 13.8 $/MWh and 69.4 $/MWh. The power baseline used for optimization
  by SAF is depicted in Fig. 12, hovering around 8 MW." The word "simulated" is applied to the
  selling price, not to the baseline.
- The renewable output used for forecasting is described as measured data from the Global Energy
  Forecasting Competition 2014. The paper does not describe a source for the baseline load.

## Finding

```python
import numpy as np
np.random.seed(5489)                      # = MATLAB rng('default')
u = np.random.random_sample(2976)         # MATLAB: u = rand(2976,1)
baseline_load = 8 + 0.3 * u[2880:2976]    # one value per time node, node 1 = draw 2880
```

- **Range and distribution.** Uniform on [8, 8.3). The published column, however, contains 38
  values below 8 (down to 7.714).
- **Stream position.** The 96 values use 96 consecutive draws, 2880 to 2975, so a program that
  drew `rand` 2880 times (or 2880 values of something else) before this column is implied.
  The screen's block is time nodes 64-72 (sheet rows 65-73, draws 2943-2951): 9 of 9 equal.
- **Other columns.** PV, Wind and Sum of PV&Wind contain values with at most 2 decimals and the
  screen reported no generator match for them (`screen/`).
- **The paper does not say** the baseline load was simulated or randomly drawn.

`python replay.py` recomputes the column and compares every cell; it exits non-zero unless the 58
claimed cells are equal. Octave/MATLAB gives the same count.

    96 time nodes: 58 equal the generated value; 37 differ by a multiple of 0.1 (not claimed); 1 differ otherwise (not claimed)

    58 of 58 claimed cells reproduced.

## Published vs generated values

<table>
<tr><th rowspan="2">Time node</th><th colspan="3">baseline load (MW)</th></tr>
<tr><th>published</th><th>generated, rounded as printed</th><th>published &minus; generated</th></tr>
<tr><td>1</td><td>8.2856375926634</td><td>8.2856375926634</td><td>0</td></tr>
<tr><td>2</td><td>8.29275619127966</td><td>8.29275619127966</td><td>0</td></tr>
<tr><td>3</td><td>7.8927436160052</td><td>8.0092743616005</td><td>-0.1165</td></tr>
<tr><td>4</td><td>8.14816455312603</td><td>8.14816455312603</td><td>0</td></tr>
<tr><td>5</td><td>8.25881663844165</td><td>8.25881663844165</td><td>0</td></tr>
<tr><td>6</td><td>7.97286284988793</td><td>8.07286284988793</td><td>-0.1</td></tr>
<tr><td>7</td><td>8.25028104911564</td><td>8.25028104911564</td><td>0</td></tr>
<tr><td>8</td><td>7.74407735772086</td><td>8.24407735772086</td><td>-0.5</td></tr>
<tr><td>9</td><td>7.88869193122269</td><td>8.18869193122269</td><td>-0.3</td></tr>
<tr><td>10</td><td>8.00067145956825</td><td>8.00067145956825</td><td>0</td></tr>
<tr><td>64</td><td>8.01607934459497</td><td>8.01607934459497</td><td>0</td></tr>
<tr><td>65</td><td>8.15810748580321</td><td>8.15810748580321</td><td>0</td></tr>
<tr><td>66</td><td>8.03565598298592</td><td>8.03565598298592</td><td>0</td></tr>
<tr><td>67</td><td>8.1140428970723</td><td>8.1140428970723</td><td>0</td></tr>
<tr><td>68</td><td>8.24384975990453</td><td>8.24384975990453</td><td>0</td></tr>
<tr><td>69</td><td>8.07322877467151</td><td>8.07322877467151</td><td>0</td></tr>
<tr><td>70</td><td>8.26532679772807</td><td>8.26532679772807</td><td>0</td></tr>
<tr><td>71</td><td>8.21379403842775</td><td>8.21379403842774</td><td>0</td></tr>
<tr><td>72</td><td>8.11344453142464</td><td>8.11344453142464</td><td>0</td></tr>
<tr><td>95</td><td>7.96134777440769</td><td>8.06134777440769</td><td>-0.1</td></tr>
<tr><td>96</td><td>8.20343182326794</td><td>8.20343182326794</td><td>0</td></tr>
</table>

First ten nodes, the screen's block (64-72) and the last two nodes; the rest is in `compare.csv`.
The published values carry 15 significant digits, so differences of a few units in the 15th digit
(up to 5.3e-15 in `compare.csv`) are floating-point spacing; for node 71 the generated value is
8.213794038427745, which rounds to the published ...775.

## Supporting observations (`python checks.py`)

1. **Classification.** 58 values equal the generated one; 37 equal it minus k x 0.1 (largest
   residual after adding k x 0.1 back: 5.3e-15); 1 (node 3) is different.
2. **Shift sizes.** k = 1: 6 nodes, k = 2: 7, k = 3: 14, k = 4: 4, k = 5: 6. The published value is
   never above the generated one.
3. **Node 3.** Published 7.8927436160052, generated 8.009274361600522. The digits after "8.00" in
   the generated value appear after "7.8" in the published one (published = 7.8 + 10 x
   (generated - 8)).
4. **Placement.** Equal and shifted nodes alternate with no visible order. Nodes 64-72 are all
   equal; nodes 1-63 are 36 of 63 equal; nodes 73-96 are 13 of 24 equal.
5. **Summary.** Published mean 8.049 MW (SD 0.177), generated mean 8.162 MW. The paper says the
   baseline is "hovering around 8 MW".
6. **Table 3.** The published baseline (7.714 to 8.296 MW) lies between the SAF's nominal power
   (7.65 MW) and its peak (10.17 MW); the generated-only range does too.

## Figure 12

Fig. 12 (page 12 of the PDF, "Power Baseline for SAF") plots 96 points between 7.7 and 8.3 on its
vertical axis, with several troughs close to 7.7. By eye, this matches the published column
(minimum 7.714), not the generated-only column (minimum 8.001). This was read from the image and
is not checked by a script.

## Not explained

- The 38 values that differ from the generated ones (time nodes 3, 6, 8, 9, 11, 14, 17, 20, 22,
  24, 25, 26, 30, 32, 35, 38, 40, 42, 43, 45, 48, 50, 53, 55, 58, 60, 63, 73, 75, 78, 82, 84, 86,
  87, 89, 91, 92, 95; see `compare.csv` rows with a nonzero `diff` larger than 1e-9). Their other
  digits are identical to the generated values, so they appear to come from the same draws, but
  the recipe does not say why the leading digits (the units and tenths) differ, and replay.py
  does not claim them. Possible explanations include a later edit of the column, a different
  program step such as a lower bound of 7.7, or hand adjustment. None is verified.
- Why draws 2880-2975 are used: what the earlier 2880 draws were is unknown.
- PV and Wind columns: no generator was found by the screen; they are not claimed.
- Fig. 11 (selling prices, "simulated") is not in the supplementary file, so it could not be
  tested against the same stream.

## Open checks

- Whether the authors' optimisation code (not published) draws `rand` for the baseline load.
- Whether an earlier version (thesis or preprint by the same authors) contains the baseline load
  and which values it shows.
- Fig. 11's data, if available.
- A zoomed reading of Fig. 12 to confirm it uses the published rather than the generated values.

## Technical notes

NumPy's legacy `random_sample` builds each double from two 32-bit words of the Mersenne Twister,
so the column begins 5,760 words into the stream. MATLAB's default stream (seed 5489) gives
bit-identical doubles. `replay.m` loads the state from `mt19937_seed5489_state.txt` in Octave and
calls `rng('default')` in MATLAB. The screen found the hit as `numpy_legacy:uniform`, seed 5489, offset 2943, map `8 + 0.3 * u`
(`screen/furnace_inputs.csv.*.json`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-10).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- The repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41598_2024_56193_MOESM1_ESM.xlsx [Sheet1], column 'baseline load' | `np.random.seed(5489)`, then `8 + 0.3 * np.random.random_sample(2952)` | `rng('default')`, then `8 + 0.3 * rand(2952, 1)` | 2943–2951 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `furnace_inputs.csv` | the supplementary sheet, transcribed (paper's column names) |
| `replay.py` | NumPy replay; writes `compare.csv`; exits non-zero on any claimed mismatch |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe for MATLAB / GNU Octave |
| `compare.csv` | published, generated, diff for all 96 values |
| `checks.py` | the supporting observations above |
| `screen/` | saved `rngdetect screen` output for all four columns of the sheet |
| `requirements.txt`, `.gitignore` | `sources/` (downloaded paper and workbook) is not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was funded by Science and Technology Project of the State Grid Corporation of China, 5400-202317586A-3-2-ZN and Xi'an Jiaotong-Liverpool University, RDF-22-01-040."
