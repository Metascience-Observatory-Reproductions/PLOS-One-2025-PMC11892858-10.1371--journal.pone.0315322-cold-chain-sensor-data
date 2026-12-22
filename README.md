# Reproducing data in "An anomaly detection scheme for data stream in cold chain logistics" with a random number generator

**Summary**

- All **4,500,000 values** in the paper's three supplementary data files (S1–S3, one 10,000 × 150
  MATLAB matrix per vehicle) are reproduced exactly, to the last bit, by MATLAB's default random
  number generator (seed 5489): one `rand(10000, 150)` matrix, each block of 30 columns scaled
  to a fixed range as `lo + (hi - lo) * rand`.
- The three files are the same 1,500,000 draws. Columns 61–150 are identical in all three files;
  columns 1–60 differ only in the range each draw is scaled to (for example 2–8, −5–0 and −25 to −15
  for the first 30 columns, the temperature bands of the three vehicles).
- The paper presents the data as sensor readings from three refrigerated vehicles in Ningbo,
  collected 1–7 December 2023, and its Data Availability statement points to these files. We
  found no statement that the values were simulated.
- Supporting observations: the files have 10,000 rows where Table 4 gives 5K instances; vehicle F,
  given as "≤-18" °C, has 30.0% of its first-block values above −18; the columns show no time
  correlation and no correlation between a node's sensors.

**Paper.** Zhibo Xie, Heng Long, Chengyi Ling, Yingjun Zhou, Yan Luo. "An anomaly detection scheme
for data stream in cold chain logistics." *PLOS One* 2025; 20(3): e0315322.
[doi:10.1371/journal.pone.0315322](https://doi.org/10.1371/journal.pone.0315322) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11892858).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** The article's Supporting Information has three MATLAB files:
   S1 File "coldChainDataA" (`pone.0315322.s001.mat`), S2 File "coldChainDataD"
   (`pone.0315322.s002.mat`) and S3 File "coldChainDataF" (`pone.0315322.s003.mat`), linked from
   the article page at [doi:10.1371/journal.pone.0315322](https://doi.org/10.1371/journal.pone.0315322)
   and downloadable from
   `https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0315322.s001`
   (and `.s002`, `.s003`). Each holds one variable, `data`, a 10,000 × 150 matrix; every cell of it
   is reproduced. The full files are 11 MB each and are not stored here.
   `PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.csv` in this
   repository is a transcription of rows 1–200 of all 150 columns of each file (90,000 cells; column
   `colJ` is `data(:,J)`), written by `extract_csv.py`, so a reader can check it against the files.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.git
   cd PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data
   ```
3. **Install.** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState(5489)`, whose `random_sample()` doubles are
   bit-identical to MATLAB's default `rand` stream and have not changed between NumPy versions.
   SciPy reads the `.mat` files. `replay.m` runs in MATLAB or GNU Octave.
4. **Run the replay on the committed transcription.**
   ```
   python replay.py
   ```
   ```
   vehicle A (pone.0315322.s001.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   vehicle D (pone.0315322.s002.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   vehicle F (pone.0315322.s003.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   (data/*.mat not found: run python fetch_data.py to check every cell of the three files)

   90000 of 90000 transcribed cells reproduced exactly (rows 1-200 of all 150 columns of the three files).
   ```
   Success is the last line `90000 of 90000 ...` and exit status 0. It writes `compare.csv`
   (published, generated and diff for every transcribed cell).
5. **Check every cell of the three published files.** Download them into `data/` (each download is
   checked against its SHA-256) and run the replay again:
   ```
   python fetch_data.py
   python replay.py
   ```
   ```
   vehicle A (pone.0315322.s001.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   vehicle D (pone.0315322.s002.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   vehicle F (pone.0315322.s003.mat), transcribed rows 1-200: 30000 of 30000 cells identical
   vehicle A, data/pone.0315322.s001.mat (10000 x 150): 1500000 of 1500000 cells identical
   vehicle D, data/pone.0315322.s002.mat (10000 x 150): 1500000 of 1500000 cells identical
   vehicle F, data/pone.0315322.s003.mat (10000 x 150): 1500000 of 1500000 cells identical
   90000 of 90000 transcribed cells reproduced exactly (rows 1-200 of all 150 columns of the three files).

   4500000 of 4500000 cells of the three published files reproduced exactly.
   ```
6. **Check it by hand, without this repository's code.** In MATLAB (in GNU Octave, replace the first
   line with `rand('state', load('mt19937_seed5489_state.txt'));`, run in this folder):
   ```matlab
   rng('default');
   u = rand(10000, 150);
   fprintf('%.17g\n', 2 + (8 - 2) * u(1, 1));       % A, data(1,1)
   fprintf('%.17g\n', 2 + (8 - 2) * u(2, 1));       % A, data(2,1)
   fprintf('%.17g\n', -5 + (0 - -5) * u(1, 1));     % D, data(1,1)
   fprintf('%.17g\n', -25 + (-15 - -25) * u(1, 1)); % F, data(1,1)
   fprintf('%.17g\n', 60 + (95 - 60) * u(1, 31));   % A, data(1,31)
   ```
   prints
   ```
   6.8883421183590734
   7.4347516224537156
   -0.92638156803410521
   -16.852763136068212
   94.089672355933871
   ```
   | printed | published cell |
   |---|---|
   | 6.8883421183590734 | S1 coldChainDataA, `data(1,1)` = 6.888342118359073 |
   | 7.4347516224537156 | S1 coldChainDataA, `data(2,1)` = 7.434751622453716 |
   | -0.92638156803410521 | S2 coldChainDataD, `data(1,1)` = -0.9263815680341052 |
   | -16.852763136068212 | S3 coldChainDataF, `data(1,1)` = -16.852763136068212 |
   | 94.089672355933871 | S1 coldChainDataA, `data(1,31)` = 94.08967235593387 |

   (17 significant digits show the whole double; the CSV stores the shortest form of the same number.)
7. **The other language.** `octave --no-gui replay.m` (or `replay` in MATLAB) prints, with the files
   in `data/`, last line:
   `4500000 of 4500000 cells of the three published files reproduced exactly in MATLAB/Octave.`

## Dataset

The Supporting Information lists "S1 File coldChainDataA", "S2 File coldChainDataD" and "S3 File
coldChainDataF" (each "(MAT)"). Each file holds one matrix, `data`, with 10,000 rows and 150 columns,
and no column names, labels or timestamps.

What the paper says about the data:

- *Experiment and results, Data and environment:* "The data collection equipments were placed on
  three CCL vehicles of a CCL company in Ningbo, Zhejiang Province, China, to collect real-time
  sensor data from the mobile vehicles and conduct experiments from December 1st to December 7th,
  2023." It continues: "There are 30 nodes in each compartment, and each node has 5 sensors", which
  detect temperature, humidity, CO₂ and O₂ concentration and pressure, "Therefore, there are 150
  dimensional data streams in each carriage. Each sensor node sends detection parameters to the
  sink node every minute."
- *Table 4* ("Vehicle information and parameters in the experiment"): vehicle A, fruits,
  temperature 2～8 °C; D, eggs and meat, 0～-5 °C; F, sea foods, ≤-18 °C; 30 nodes and "5K"
  instances each.
- *Data Availability:* "All relevant data are within the manuscript and its Supporting Information
  files. I have uploaded three datasets in supporting information."
- *Author response to Decision Letter 1* (reviewer point 10): "The experiments datasets in the paper
  are from real-world cold chain logistics scenarios."

The only random procedures the paper describes are those of the isolation forest itself (random
sub-sampling, random feature and split selection). We found no sentence saying the data files were
simulated.

## Finding

The complete program, in MATLAB, the language the files were saved from (their header reads
"MATLAB 5.0 MAT-file, Platform: PCWIN64"):

```matlab
% MATLAB's default generator: Mersenne Twister, seed 5489
rng('default');
u = rand(10000, 150);          % 1,500,000 uniform draws, filled column by column

% Vehicle A: S1 File coldChainDataA (pone.0315322.s001.mat)
data = zeros(10000, 150);
data(:,   1:30)  =   2 + (8 - 2)    * u(:,   1:30);    % 2 to 8 (Table 4: 2 ~ 8 degC)
data(:,  31:60)  =  60 + (95 - 60)  * u(:,  31:60);    % 60 to 95
data(:,  61:90)  =  80 + (120 - 80) * u(:,  61:90);    % 80 to 120
data(:,  91:120) =   0 + (2 - 0)    * u(:,  91:120);   % 0 to 2
data(:, 121:150) =  18 + (22 - 18)  * u(:, 121:150);   % 18 to 22
save('coldChainDataA.mat', 'data');

% Vehicle D: S2 File coldChainDataD (pone.0315322.s002.mat), the same draws u
data = zeros(10000, 150);
data(:,   1:30)  =  -5 + (0 - -5)   * u(:,   1:30);    % -5 to 0 (Table 4: 0 ~ -5 degC)
data(:,  31:60)  =  70 + (98 - 70)  * u(:,  31:60);    % 70 to 98
data(:,  61:90)  =  80 + (120 - 80) * u(:,  61:90);    % 80 to 120
data(:,  91:120) =   0 + (2 - 0)    * u(:,  91:120);   % 0 to 2
data(:, 121:150) =  18 + (22 - 18)  * u(:, 121:150);   % 18 to 22
save('coldChainDataD.mat', 'data');

% Vehicle F: S3 File coldChainDataF (pone.0315322.s003.mat), the same draws u
data = zeros(10000, 150);
data(:,   1:30)  = -25 + (-15 - -25) * u(:,   1:30);   % -25 to -15 (Table 4: <= -18 degC)
data(:,  31:60)  =  70 + (95 - 70)   * u(:,  31:60);   % 70 to 95
data(:,  61:90)  =  80 + (120 - 80)  * u(:,  61:90);   % 80 to 120
data(:,  91:120) =   0 + (2 - 0)     * u(:,  91:120);  % 0 to 2
data(:, 121:150) =  18 + (22 - 18)   * u(:, 121:150);  % 18 to 22
save('coldChainDataF.mat', 'data');
```

- **Distribution.** Every column is uniform over a fixed range: five blocks of 30 columns (one
  column per node), each block with its own range. The file does not name the sensors. The first
  block's ranges are the temperature bands of Table 4 for vehicles A and D; for F the range is −25
  to −15.
- **Stream positions.** One run of 1,500,000 draws, 0 to 1,499,999, in MATLAB's column-major order:
  column `j` holds draws `10000*(j-1)` to `10000*j - 1`. The three files each use all of them; the
  generator was restarted, or the same draws reused, for each vehicle.
- **Exactness.** Every cell equals `lo + (hi - lo) * u` bit for bit (no rounding anywhere); the
  form `(hi - lo) * u + lo` gives the same doubles.
- **No derived values.** The files contain no other variables.
- The paper does not say the values were simulated.

Running and checking it: see "How to reproduce".

## Published vs generated values

The first two rows and row 200 of the first column of each block, all three files (from
`compare.csv`, shown to 6 decimals; every one of the 90,000 transcribed pairs has diff 0, and
`replay.py` compares all 4,500,000 cells of the files):

<table>
<tr><th rowspan="2">Vehicle (file)</th><th rowspan="2">Row</th><th colspan="2"><code>data(:,1)</code></th><th colspan="2"><code>data(:,31)</code></th><th colspan="2"><code>data(:,61)</code></th><th colspan="2"><code>data(:,91)</code></th><th colspan="2"><code>data(:,121)</code></th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>A (pone.0315322.s001.mat)</td><td>1</td><td>6.888342</td><td>6.888342</td><td>94.089672</td><td>94.089672</td><td>116.936396</td><td>116.936396</td><td>0.962938</td><td>0.962938</td><td>20.687309</td><td>20.687309</td></tr>
<tr><td>A (pone.0315322.s001.mat)</td><td>2</td><td>7.434752</td><td>7.434752</td><td>90.781599</td><td>90.781599</td><td>104.675981</td><td>104.675981</td><td>0.928319</td><td>0.928319</td><td>18.807517</td><td>18.807517</td></tr>
<tr><td>A (pone.0315322.s001.mat)</td><td>200</td><td>6.768989</td><td>6.768989</td><td>72.092962</td><td>72.092962</td><td>111.655714</td><td>111.655714</td><td>1.691354</td><td>1.691354</td><td>20.513932</td><td>20.513932</td></tr>
<tr><td>D (pone.0315322.s002.mat)</td><td>1</td><td>-0.926382</td><td>-0.926382</td><td>97.271738</td><td>97.271738</td><td>116.936396</td><td>116.936396</td><td>0.962938</td><td>0.962938</td><td>20.687309</td><td>20.687309</td></tr>
<tr><td>D (pone.0315322.s002.mat)</td><td>2</td><td>-0.471040</td><td>-0.471040</td><td>94.625279</td><td>94.625279</td><td>104.675981</td><td>104.675981</td><td>0.928319</td><td>0.928319</td><td>18.807517</td><td>18.807517</td></tr>
<tr><td>D (pone.0315322.s002.mat)</td><td>200</td><td>-1.025843</td><td>-1.025843</td><td>79.674370</td><td>79.674370</td><td>111.655714</td><td>111.655714</td><td>1.691354</td><td>1.691354</td><td>20.513932</td><td>20.513932</td></tr>
<tr><td>F (pone.0315322.s003.mat)</td><td>1</td><td>-16.852763</td><td>-16.852763</td><td>94.349766</td><td>94.349766</td><td>116.936396</td><td>116.936396</td><td>0.962938</td><td>0.962938</td><td>20.687309</td><td>20.687309</td></tr>
<tr><td>F (pone.0315322.s003.mat)</td><td>2</td><td>-15.942081</td><td>-15.942081</td><td>91.986856</td><td>91.986856</td><td>104.675981</td><td>104.675981</td><td>0.928319</td><td>0.928319</td><td>18.807517</td><td>18.807517</td></tr>
<tr><td>F (pone.0315322.s003.mat)</td><td>200</td><td>-17.051686</td><td>-17.051686</td><td>78.637830</td><td>78.637830</td><td>111.655714</td><td>111.655714</td><td>1.691354</td><td>1.691354</td><td>20.513932</td><td>20.513932</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Size.** Each file is 10,000 rows × 150 columns. Table 4 gives "5K" instances per vehicle, and
   the text's "40 bits" per value and "30 Mbits" per carriage equal 150 × 5,000 × 40 bits; the
   files hold 150 × 10,000 values (60,000,000 bits at 40 bits each).
2. **Ranges.** Every block fills its range from end to end (for example vehicle A, columns 1–30:
   2.0000 to 8.0000). Vehicle F's first block spans −24.9999 to −15.0000: 89,940 of 300,000 cells
   (30.0%), and 2,969 of 10,000 in column 1 (29.7%), are above −18, while Table 4 gives F's
   temperature as "≤-18" °C.
3. **The three vehicles share their values.** Columns 61–150 are identical, cell for cell, in all
   three files (900,000 of 900,000 cells, A = D and A = F). Columns 1–60, rescaled to 0–1 by each
   file's own range, agree to within 6.7 × 10⁻¹⁶.
4. **No time correlation.** The lag-1 autocorrelation of the 150 columns ranges from −0.0309 to
   0.0343 (mean −0.0001). The Methods say: "First, there is an obvious time correlation between the
   historical data collected by the same sensor."
5. **No correlation between a node's sensors.** For the 300 pairs of columns of one node in
   different blocks, r ranges from −0.0242 to 0.0280. The Methods say "the temperature and humidity
   in the space have significant negative correlation".
6. **Table 6 does not follow from the files.** Table 6 reports sliding-window variances that fall
   with window length (temperature 6.12 at window 10, 4.38 at 200). In the files, the mean
   sliding-window variance of each block's first column is flat across window lengths and equals
   the uniform variance (hi − lo)²/12: for vehicle A 2.99 / 2.98 / 2.98 (windows 10 / 200 / 400) in
   column 1, 0.33 in column 91, 1.34 in column 121, about 101 and 134 in columns 31 and 61. None of
   the 15 block columns in the three files gives Table 6's values.
7. **File dates.** The three file headers read "Created on: Fri Oct 25 08:40:35 2024", "08:40:39"
   and "08:40:43": four seconds apart, on 25 October 2024. The article's peer-review record dates the
   authors' response to the first decision letter, in which they write "I have added the dataset
   information", to 27 October 2024.

## Figures

No figure plots the file values: Figs 1–3 are diagrams, and Figs 4–7 show performance indicators
and ROC curves of the detection algorithms, so there is no figure comparison.

## Not explained

- **Which sensor each block is.** The files carry no labels. The text lists the five quantities
  as temperature, humidity, CO₂, O₂ and pressure; Table 4 lists them as temperature, CO₂, O₂,
  humidity, pressure. The ranges of columns 31–150 (60–98, 80–120, 0–2, 18–22) do not say which is
  which.
- **The paper's results.** Tables 7–13 and Figs 4–7 report precision, recall, F1, AUC and running
  times of anomaly detection. The files contain no anomaly labels, so these cannot be recomputed
  from them, and how they were obtained is not explained by the files.
- **Table 6.** Its variances are not reproduced by any column of the files (observation 6).
- Nothing in the files is left unreproduced: every one of the 4,500,000 cells equals the recipe.

## Open checks

- Whether the authors hold other sensor data from the three vehicles (the "5K" instances of Table 4,
  timestamps, anomaly labels) that the published results were computed from.
- We did not search for an earlier version of this work (thesis, preprint or conference paper).
- The Response to Reviewers attachment (`Response to Reviewers.docx`) was not examined beyond the
  text reproduced in the article's peer-review record.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-file screen, 2026-12-22).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Technical notes

- MATLAB's `rng('default')` is the Mersenne Twister MT19937 seeded with 5489; its `rand` doubles are
  53-bit values built from two 32-bit outputs, the same construction as NumPy's legacy
  `RandomState(5489).random_sample()`. `replay.py` reshapes 1,500,000 NumPy draws in Fortran
  (column-major) order to match `rand(10000, 150)`.
- GNU Octave seeds MT19937 differently, so `replay.m` loads MATLAB's seed-5489 state (624 words and
  the position) from `mt19937_seed5489_state.txt`.
- The screen matched the first 16,000 draws (column 1 and the first 6,000 cells of column 2 of each
  file), which is the length of its index; the rest of each file was found by extending the same
  stream.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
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
| F1B1 | pone.0315322.s001.mat [data], column 'd | `np.random.seed(5489)`, then `2 + 6 * np.random.random_sample(10000)` | `rng('default')`, then `2 + 6 * rand(10000, 1)` | 0–9999 | 10000 of 10000 |
| F1B2 | pone.0315322.s001.mat [data], column 'd | `np.random.seed(5489)`, then `2 + 6 * np.random.random_sample(16000)` | `rng('default')`, then `2 + 6 * rand(16000, 1)` | 10000–15999 | 6000 of 6000 |
| F2B1 | pone.0315322.s002.mat [data], column 'd | `np.random.seed(5489)`, then `-5 + 5 * np.random.random_sample(10000)` | `rng('default')`, then `-5 + 5 * rand(10000, 1)` | 0–9999 | 10000 of 10000 |
| F2B2 | pone.0315322.s002.mat [data], column 'd | `np.random.seed(5489)`, then `-5 + 5 * np.random.random_sample(16000)` | `rng('default')`, then `-5 + 5 * rand(16000, 1)` | 10000–15999 | 6000 of 6000 |
| F3B1 | pone.0315322.s003.mat [data], column 'd | `np.random.seed(5489)`, then `-25 + 10 * np.random.random_sample(10000)` | `rng('default')`, then `-25 + 10 * rand(10000, 1)` | 0–9999 | 10000 of 10000 |
| F3B2 | pone.0315322.s003.mat [data], column 'd | `np.random.seed(5489)`, then `-25 + 10 * np.random.random_sample(16000)` | `rng('default')`, then `-25 + 10 * rand(16000, 1)` | 10000–15999 | 6000 of 6000 |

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
| `README.md` | this write-up |
| `PLOS-One-2025-PMC11892858-10.1371--journal.pone.0315322-cold-chain-sensor-data.csv` | rows 1–200 of all 150 columns of S1–S3, transcribed (`colJ` = `data(:,J)`) |
| `fetch_data.py` | downloads S1–S3 from PLOS into `data/` and checks their SHA-256 |
| `extract_csv.py` | writes the CSV transcription from the files in `data/` |
| `replay.py` | regenerates the files with NumPy and compares every transcribed cell, and every cell of the files when present; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `checks.py` | supporting observations 1–7 (needs `data/`) |
| `compare.csv` | published, generated and diff for every transcribed cell |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python fetch_data.py
python replay.py
python checks.py
octave --no-gui replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This research was funded by Commonweal Projects of Zhejiang Province (Grant No. LGN20F010001) and Innovation and Entrepreneurship Project for College Students (Grant No. 202310876023 and s202310876033) awarded to ZX, HL and CL. The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
