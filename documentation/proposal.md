# Proposal

Justin Panther · BUAN 314-370 · "Ready for 100?"

## Problem statements

Written in my own words and checked with course Prompt 1.4 (0 problems in the final drafts; see prompt_log.md, Entry 16).

| Version | Statement |
|---|---|
| Descriptive | The runner that wants to perform a 100 mile race will be able to see how runners finishing in the top half (as a share % of finishers) and finish time (In hours) differed in age, avg of past placement (percentile, 0=fastest, 1=slowest, fast being smaller due to faster finish times being less time), # of prior ultras, one row being an athlete_id+event name+event dates (3 variables-composite key) and the population is race finishes (190,858) in 100 mile races from 1870 to 2022 worldwide. When the runner sees the difference they will learn which runners were the fastest finishers and in the top half, it would let them plan how many ultras they should do and what their avg prior placement should be in order to have the lowest finish time in the 100 mile and/or being in the top half of the placers of the race |
| Predictive | For the runner that signs up for a 100 mile race that day can use only their own history (# of prior ultras, avg prior placing, past finish times of 100 milers, age) to run a regression to predict finish time in hours and predict the yes/no target of finishing in the top-half. Why this is valuable to a runner is because they can be strategic on when to tell their crew to be at specific aid stations, how to pace themselves and when to pack their light going into the night, how long until they need to charge their light on the run or swap light batteries. Why its valuable for the yes/no target of top-half because they can choose to compete or just finish strong. one row being an athlete_id+event name+event dates (3 variables-composite key) and the population is race finishes (190,858) in 100 mile races from 1870 to 2022 worldwide. |
| Prescriptive | The runner can determine the number of ultras that should be performed before going into any 100 miler, this will minimize finish time (in hours), the limit is 5 ultras per year to avoid injury. This is valuable for a runner so they can plan accordingly and sign up for the # of ultras that the data states will bring down finish time prior to attending a 100 miler to minimize finish time. one row being an athlete_id+event name+event dates (3 variables-composite key) and the population is race finishes (190,858) in 100 mile races from 1870 to 2022 worldwide. |

## Candidate data sources (links opened by me, November 30, 2026)

| # | Data set | Publisher | Address |
|---|---|---|---|
| 1 | The big dataset of ultra-marathon running (chosen) | David (aiaiaidavid), Kaggle | https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running |
| 2 | TWO_CENTURIES_OF_UM_RACES (re-upload of #1) | Fatih Yavuz, Kaggle | https://www.kaggle.com/datasets/fatihyavuzz/two-centuries-of-um-races |
| 3 | DUV Ultra Marathon Statistics | Deutsche Ultramarathon-Vereinigung | https://statistik.d-u-v.org/faq.php |
| 4 | Western States 100 results | Western States Endurance Run | https://www.wser.org/results/ |
| 5 | Ultra Marathon Dataset | hadley laine, Kaggle | https://www.kaggle.com/datasets/hadleylaine/ultra-marathon-dataset |
| 6 | UTMB world race data | Poirot, Kaggle | https://www.kaggle.com/datasets/mgpoirot/utmb-world-race-daa |

## Viability scorecard

Course Prompt 2.4, November 30, 2026 (prompt_log.md, Entry 21). Decision: **go**.

| Criterion | Score (pass, concern, fail) | Evidence | What would resolve it |
|---|---|---|---|
| Access | Pass | Downloaded free with kagglehub on November 19, 2026, no sign-in; SHA-256 checksums recorded. | — |
| License | Pass | Kaggle page license: CC0: Public Domain. The file (about 830 MB) is over GitHub's limit, so the repository carries scripts/01_download.py. | — |
| Relevance | Pass | Finish time from Athlete performance; top half, age, prior ultras and average past placing built from columns (features engineering approved by Dr. Levkoff). | — |
| Granularity | Concern | One row = one athlete's result in one race, but Athlete ID + Event name + Event dates has 18,813 duplicated identifiers (123 rows in 100-mile races); most repeated groups hold different birth years. | A written step-5 rule for duplicated rows; race key includes distance; limitation noted. |
| Size | Pass | 190,858 100-mile rows; 7,461,195 rows in the file; loads on a laptop. | — |
| Variable mix | Pass | Numeric: finish time, age, year, race size, prior ultras, average past placing. Categorical: gender (M/F after 46 X rows), country, age category. Yes/no: top half. | — |
| Correlation | Pass | Finish time: race size 0.45, average past placing 0.32. Top half: average past placing -0.51, age -0.17. | — |
| Documentation | Concern | Publisher page lists column names and types only; fuller definitions on a re-upload page; speed scale undocumented. | Cite both pages and the DUV FAQ in the codebook; mark UNDOCUMENTED where nothing defines a column. |
| Provenance | Concern | Page says the data came from public websites; original publisher not named (likely DUV, not confirmed). Page states 7,461,226 rows; the file has 7,461,195. Instructor accepted Kaggle-level provenance (November 30, 2026). | Optional: match a few records against DUV result pages. |
| Privacy and ethics | Concern | Names replaced by Athlete ID, but Athlete club sometimes holds a person's name; original site's terms not checked. | Leave Athlete club out of the processed data. |
| Room to grow | Pass | Lever (number of ultras before a 100-miler, capped at 5 per year) can be built from Athlete ID and Year of event. Missing: training volume. | — |
