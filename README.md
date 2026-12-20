# Ready for 100?

**How age, prior ultras and past placing relate to 100-mile ultramarathon results**

Justin Panther · BUAN 314-370 · University of San Diego · Fall 2026

## Deliverables

| Deliverable | Link |
|---|---|
| Static report (PDF) | [report/static_report.pdf](report/static_report.pdf) |
| Static report LaTeX source (Overleaf) | https://github.com/justinpanther11/buan314-370-report-panther (a copy of report/static; update it with `git subtree push --prefix=report/static report main`) |
| Interactive report (GitHub Pages) | https://justinpanther11.github.io/buan314_370_381_project_Panther/ |
| Postmortem: the AI assistant as a partner | [documentation/postmortem.md](documentation/postmortem.md) (evidence: [documentation/postmortem_evidence.md](documentation/postmortem_evidence.md)) |

## Problem statements

In my own words (from `documentation/My own words for the descriptive, predic,prescrip.txt`):

**Descriptive.** The runner that wants to perform a 100 mile race will be able to see how runners finishing in the top half (as a share % of finishers) and finish time (In hours) differed in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast being smaller due to faster finish times being less time), # of prior ultras, one row being an athlete_id+race_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide. When the runner sees the difference they will learn which runners were the fastest finishers and in the top half, it would let them plan how many ultras they should do and what their avg prior placement should be in order to have the lowest finish time in the 100 mile and/or being in the top half of the placers of the race

**Predictive.** When a runner signs up for a 100 mile race, they can use only their own history from earlier calendar years (# of prior ultras, # of prior 100 milers, avg prior placing, age) to run a regression to predict finish time in hours and to predict the yes/no target of finishing in the top half. Why this is valuable to a runner is because they can be strategic on when to tell their crew to be at specific aid stations, how to pace themselves and when to pack their light going into the night, how long until they need to charge their light on the run or swap light batteries. Why it's valuable for the yes/no target of top half is because they can choose to compete or just finish strong. One row is an athlete_id + race_id (2 variables, a composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.

**Prescriptive.** The runner can determine the number of ultras that should be performed before going into any 100 miler, this will minimize finish time (in hours), the limit is 5 ultras per year to avoid injury. This is valuable for a runner so they can plan accordingly and sign up for the # of ultras that the data states will bring down finish time prior to attending a 100 miler to minimize finish time. one row being an athlete_id+race_id (2 variables-composite key) and the population is race finishes (183,544) in 100 mile races from 1870 to 2022 worldwide.

## Data

| | |
|---|---|
| Source | "The big dataset of ultra-marathon running", Kaggle user aiaiaidavid: https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running |
| License | CC0: Public Domain (CC0-1.0) |
| How to obtain | You do not need to download anything by hand. `scripts/01_download.py` (step 1 of the master script) downloads the file with `kagglehub`, no Kaggle account or sign-in needed, into `data/raw`. The raw file (about 830 MB) is not stored in this repository. |
| Provenance | `documentation/data_provenance.md`: version, file size, checksum, row count |
| Processed file | `data/processed/hundred_mile_finishes.csv`: 183,544 rows (one 100-mile finish each), 22 columns, described in `documentation/codebook.md` |

## Software

- Python 3.13.3
- pandas 3.1.1, numpy 2.5.5, matplotlib 3.11.2, statsmodels 0.15.0, kagglehub 1.0.3 (pinned in `requirements.txt`)
- An internet connection for the first run (the download in step 1)

## How to run everything

You need only Python installed.

1. Download this repository (green **Code** button → **Download ZIP**) and unzip it.
2. Open a terminal in the unzipped project folder.
3. Install the packages: `py -m pip install -r requirements.txt` (Mac/Linux: `python3 -m pip install -r requirements.txt`).
4. Run the master script: `py run_all.py` (Mac/Linux: `python3 run_all.py`).
5. Find the results in `output/tables`, `output/figures` and `documentation/`; the list of every file the run wrote is in `output/run_all_report.txt`.

**Expected run time:** about 19 minutes (18.7 minutes, 1,120 s, on a Windows laptop on December 17, 2026, 28 steps, before 27_report_tables.py was added; with the raw file already downloaded). The first run also downloads about 830 MB, which adds time depending on the connection. The slowest step is 12_cleaning_plan_counts.py (about 4.7 minutes).

## Folder map

```
run_all.py            master script: runs every step below in order
requirements.txt      Python packages and versions
data/
  raw/                downloaded data, never changed (not in the repository; step 01 gets it)
  processed/          hundred_mile_finishes.csv, written by step 13
scripts/              numbered steps 01-29, plus project_style.py and view_tables.py
output/
  tables/             every summary table and model result (CSV)
  figures/            every figure (PNG and PDF)
documentation/        provenance, audit, cleaning plan, wrangling log, codebook,
                      exploration plan, figure and model notes, sources, prompt log
report/               static report (LaTeX, compiled in Overleaf)
docs/                 interactive HTML report (GitHub Pages)
presentation/         slides
```

## Script table

Run order is the step number; the master script runs them in this order. "Raw" is `data/raw/TWO_CENTURIES_OF_UM_RACES.csv`; "processed" is `data/processed/hundred_mile_finishes.csv`. Every script also uses the Python standard library.

| Order | Script | What it does | Reads | Writes | Packages |
|---|---|---|---|---|---|
| 1 | 01_download.py | Downloads the raw data and the two Kaggle data cards; records provenance. Never overwrites a raw file. | Kaggle (internet) | data/raw/ files; documentation/data_provenance.md | kagglehub, pandas |
| 2 | 02_inspect.py | First look at the raw files: size, columns, types, missing values, example rows. | Raw | nothing (prints only) | pandas |
| 3 | 03_correlation_screen.py | First correlation screen, all races and 100-mile races. | Raw | nothing | pandas |
| 4 | 04_check_100_mile.py | Counts how much data a 100-mile-only project has. | Raw | nothing | pandas |
| 5 | 05_screen_age_experience.py | Correlation screen with age and experience built in memory. | Raw | nothing | pandas |
| 6 | 06_screen_candidate_targets.py | Tests candidate targets against the 0.2 bar. | Raw | nothing | pandas |
| 7 | 07_inspect_prompt_2_2.py | Inspects the downloaded file against the data dictionaries. | Raw | nothing | pandas |
| 8 | 08_check_duplicates_and_race_key.py | Looks at duplicated identifiers; redoes the target screen with distance in the race key. | Raw | nothing | pandas |
| 9 | 09_ultras_per_year.py | How many ultras runners finish per year. | Raw | nothing | pandas |
| 10 | 10_check_provenance_gaps.py | Settles three unverified provenance fields. | Raw | nothing | pandas |
| 11 | 11_audit.py | Audits every column and lists every problem with counts. | Raw | documentation/data_audit.md | pandas |
| 12 | 12_cleaning_plan_counts.py | Counts the rows each cleaning option affects; writes the plan with my decisions. | Raw | documentation/cleaning_plan.md | pandas |
| 13 | 13_clean.py | Carries out the 29 approved cleaning steps. | Raw | processed; documentation/wrangling_log.md | pandas |
| 14 | 14_codebook.py | Writes one codebook row per variable, numbers computed from the data. | Processed | documentation/codebook.md | pandas |
| 15 | 15_check_extremes.py | Shows extreme values of finish time and prior ultras. | Processed | nothing | pandas |
| 16 | 16_check_splits.py | Counts the "100mi split" rows inside longer timed races. | Raw, processed | nothing | pandas |
| 17 | 17_validate.py | Five tests that guard the processed data (PASS/FAIL); stops the run if any fails. | Raw, processed, codebook, wrangling log | nothing | pandas |
| 18 | 18_explore.py | Summary tables for the 12 exploration sub-questions. | Processed, codebook | output/tables/q01a … q12e (26 tables); output/figures/q12_correlation_heatmap.png | pandas, numpy, matplotlib |
| 19 | 19_check_q7_experience.py | Age gap by top half within each prior-ultras group. | Processed | output/tables/q07_check1_age_gap_by_prior_ultras.csv | pandas, numpy |
| 20 | 20_check_q7_gender.py | Age gap by top half for men and women separately. | Processed | output/tables/q07_check2a, q07_check2b | pandas |
| 21 | 21_check_q10.py | Checks for finish times by decade. | Processed | output/tables/q10_check1, q10_check3 | pandas |
| 22 | 22_compare_with_screen.py | Correlations after cleaning against the first screen. | Raw, processed | output/tables/q12f_change_since_screen.csv | pandas |
| 23 | project_style.py (helper) | Project colors and style; checks colors for color-vision deficiency. | nothing | output/palette.json; output/figures/style_sample (PNG, PDF) | matplotlib, numpy |
| 24 | 23_figures.py | The report figures 5, 7, 8, 9, 11 and 12 and the table behind each. | Processed, codebook | output/figures/fig05 … fig12 (PNG, PDF); output/tables/fig05 … fig12_summary.csv | pandas, numpy, matplotlib |
| 25 | 24_explorer_table.py | Summary table for the explorer in the HTML report. | Processed | output/tables/explorer_summary.csv | pandas, numpy |
| 26 | 25_predictor_candidates.py | Evidence for candidate predictors (fits nothing). | Processed | output/tables/p8_1a, p8_1b | pandas |
| 27 | 26_models.py | Model 1 (finish time) and Model 2 (top half, linear probability model), ordinary linear regression on all usable rows; scenario predictions. | Processed, codebook | output/tables/model1_*, model2_*, scenario_predictions.csv; output/figures/model1_*, model2_* (PNG, PDF) | pandas, numpy, matplotlib, statsmodels |
| 28 | 27_report_tables.py | Tables, model equations and figure copies for the LaTeX report, read from the saved files. | output/tables, output/figures, codebook, wrangling log | report/static/tables, report/static/figures | pandas |
| 29 | 28_page_data.py | Data for the interactive HTML report: the summary behind every figure, table and the explorer, from the processed data, in one file; adds its section to the wrangling log. | Processed, codebook, output/tables (check only) | output/page_data.json; the data block in docs/index.html; documentation/wrangling_log.md (page-data section) | pandas, numpy, matplotlib, statsmodels |
| 30 | 29_explorer_check.py | Check for the explorer: recomputes from the processed data what the explorer's table and one bar show for three menu choices. Changes nothing. | Processed | Printed in the terminal only | pandas |
| 31 | view_tables.py (helper) | Writes every table into one text file for reading. | Processed, output/tables | output/all_tables.txt | pandas |

## AI-use statement

I utilized Claude Code assistant for the project. I used it for prompts, drafting rough interpretations, mainly to provide visualizations on the data, the values we were comparing and interpreting, and guidance on how to properly use vocabulary to explain: the prediction for the step to come, the step results, and why I believed a variable, step, or verification step was important. I mainly used verify portions of prompt cards and reading the results of code run after the prompt card. Once I witnessed the verification step was executed, and witnessed no errors or hidden steps the AI assistant might've taken, only then would I proceed to the next step.

The full record of prompts is in `documentation/prompt_log.md`.
