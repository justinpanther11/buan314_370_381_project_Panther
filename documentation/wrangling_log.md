# Wrangling log

Written by scripts/13_clean.py (course Prompt 5.3); rerun the script instead of editing. Steps are listed in the order they are applied (exact copies first, then split rows, 100-mile rows kept last). Raw file: 7,461,195 rows; processed file: 183,544 rows.

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| 15 | Dropped 50 extra exact copies (identical in all 13 columns), kept one of each | A copy would count one race twice in a runner's history and in the race ranks | 7,461,195 | 7,461,145 | scripts/13_clean.py |
| 28 | Removed 190,327 split rows: times taken partway through a longer timed race (event name contains 'split', except Cloudsplitter 100 and the Wood Splitter races, plus 2 Taipei and 4 '6 Days UMF' names) | Not races of their own; most split runners also have the full timed race, so keeping them double-counts events in runners' histories | 7,461,145 | 7,270,818 | scripts/13_clean.py |
| 1 | Renamed the 13 columns to short names | Easier to use in code; the codebook keeps the original names | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 2 | Dropped column club | Privacy (sometimes holds a person's name); not used | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 3 | Dropped column avg_speed_raw | Speed = distance / time, so it would leak the target | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 4 | Dropped column age_category | Rougher copy of birth year; not used | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 5 | Standardized 4,047 distance spellings (trim, lower case, 'k' = 'km'); stage-race text left as written | Same race type was written several ways; decides which rows are 100-mile | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 6 | Created distance_mi (km x 0.621371 for km) and race_kind (distance / timed / other) | Needed to find 100-mile races written in km | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 7 | Defined 100-mile rows: 99 to 101 miles (183,641 rows); applied in step 27 | 161 km is 100 miles; one mile either way allows for rounding | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 8 | Created finish_hours from the time (days + h:mm:ss), distance races only | My numeric target | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 9 | Marked 228 zero finish times missing; rows kept | 0:00:00 h is not a real finish; the race still counts in the runner's history | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 29 | Marked 4 100-mile finish times under 11 hours missing; rows kept | Faster than the fastest 100 miles ever run (about 11 hours); no maximum set | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 10 | Marked 1,107 performances written as time + 'km' missing; rows kept | Neither a time nor a distance | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 11 | Upper-cased 6 country codes (swe, Ned) | Same country written two ways | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 12 | Marked 46 gender values 'X' missing; rows kept | Not explained by either data dictionary; too few to estimate | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 14 | Marked 322 impossible birth years missing (age under 10 or over 90); 8 then refilled by the same-runner fill; rows kept | The race result is valid; the runner's other rows may hold the real birth year | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 13 | Same-runner fill: 25,414 of 586,002 missing birth years copied from the same Athlete ID's other rows (one agreed value, age 10 to 90); the rest stay missing; rows kept | Recovers a real recorded value; no multiple imputation (small share) | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 18 | Created race_id = event name + event dates + standardized distance (80,227 races) | Two races of one event on the same weekend must not be ranked together | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 16 | Found 33,835 rows where one Athlete ID appears twice in one race; kept for race size, ranks and histories; their 97 100-mile rows are left out in step 27 | Their history mixes two people, so their drivers cannot be trusted | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 17 | Created race_size = rows counted in the race (83,039 rows where it differs from the stated number) | Matches the rows the race percentile is computed from | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 19 | Kept Year of event (start year) as the year; event dates left as text (no change) | History uses calendar years, so only the year is needed | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 20 | Created age = year - birth_year | Driver | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 21 | Created prior_ultras: the runner's ultras in earlier calendar years, from all rows | Driver; earlier years only, so a later race is never counted | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 22 | Created prior_100s: same rule, 100-mile rows only | Driver | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 23 | Created race_pct: rank of finish time within race_id (0 to 1, smaller = faster), distance races only | Place in the race; timed races not ranked (runners may stop early by choice) | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 24 | Created avg_past_pct: mean race_pct over earlier calendar years, rounded to 10 decimal places; missing when none; not imputed | Driver; first-timers have no past placing | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 25 | Created top_half = 1 if race_pct <= 0.5, else 0 | Yes/no target | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 26 | Created female = 1 for F, 0 for M, missing otherwise | Gender as a number for the regressions | 7,270,818 | 7,270,818 | scripts/13_clean.py |
| 27 | Kept the 100-mile rows (183,641) minus the 97 shared-ID rows | The analysis rows; drivers were built from all rows first | 7,270,818 | 183,544 | scripts/13_clean.py |

<!-- page data (scripts/28_page_data.py) -->
## Page data for the interactive report

Written by scripts/28_page_data.py (course Prompt 11.1); rerun the script instead of editing. Nothing is removed from or changed in the processed file; these are summaries saved in output/page_data.json for the HTML report. No sampling. No identifiers of people or races.

| View | How the data were summarized | Rounding | Rows used | Records in the file |
|---|---|---|---|---|
| Figure 5 | Rows and median finish hours per tenth of average past placement | 4 decimals | 170,627 | 10 |
| Figure 7 | Rows, mean, quartiles, median and whisker ends (1.5 × IQR) of age, by group and top half | 4 decimals | 180,963 | 6 |
| Figure 8 | Rows, rows in the top half and share, per prior-ultras group | 4 decimals | 183,540 | 6 |
| Figure 9 | Rows and median finish hours per age group × prior-ultras group | 4 decimals | 180,963 | 30 |
| Figure 11 | Rows, median finish time and top-half share, missing vs not missing | 4 decimals | 183,540 | 4 |
| Figure 12 | Correlation and rows for each of 10 pairs (each pair uses rows where both values are known) | 4 decimals | up to 183,544 | 10 |
| Explorer | Rows, median finish hours, rows in the top half and share for every age band × prior-ultras group × tenth, each with an All choice; groups under 30 runners marked small | 2 decimals | 183,540 | 588 |
| Model 1 figures (2) | Finishes counted in a 60-wide hexagon grid (the same grid as the static figures), hexagon centers kept | 4 decimals | 169,262 | 390 + 1307 |
| Model 2 figure | Finishes counted in 60 bins of predicted probability, one panel per actual outcome | 4 decimals (bin edges) | 169,262 | 120 |
| Tables 1-6 | Key variables (range, median, counts, missing); both models' estimates; fit; predicted against actual at 0.5; the four cases | 4 decimals for estimates; as printed in the static report for the rest | 183,544 / 169,262 | 6 + 5 + 5 + 8 + 2 + 4 |
