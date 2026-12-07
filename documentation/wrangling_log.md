# Wrangling log

Written by scripts/13_clean.py (course Prompt 5.3); rerun the script instead of editing. Steps are listed in the order they are applied (exact copies first, 100-mile rows kept last). Raw file: 7,461,195 rows; processed file: 190,824 rows.

| Step | What changed | Why | Rows before | Rows after | Script |
|---|---|---|---|---|---|
| 15 | Dropped 50 extra exact copies (identical in all 13 columns), kept one of each | A copy would count one race twice in a runner's history and in the race ranks | 7,461,195 | 7,461,145 | scripts/13_clean.py |
| 1 | Renamed the 13 columns to short names | Easier to use in code; the codebook keeps the original names | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 2 | Dropped column club | Privacy (sometimes holds a person's name); not used | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 3 | Dropped column avg_speed_raw | Speed = distance / time, so it would leak the target | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 4 | Dropped column age_category | Rougher copy of birth year; not used | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 5 | Standardized 4,047 distance spellings (trim, lower case, 'k' = 'km'); stage-race text left as written | Same race type was written several ways; decides which rows are 100-mile | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 6 | Created distance_mi (km x 0.621371 for km) and race_kind (distance / timed / other) | Needed to find 100-mile races written in km | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 7 | Defined 100-mile rows: 99 to 101 miles (190,921 rows); applied in step 27 | 161 km is 100 miles; one mile either way allows for rounding | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 8 | Created finish_hours from the time (days + h:mm:ss), distance races only | My numeric target | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 9 | Marked 236 zero finish times missing; rows kept | 0:00:00 h is not a real finish; the race still counts in the runner's history | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 10 | Marked 1,126 performances written as time + 'km' missing; rows kept | Neither a time nor a distance | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 11 | Upper-cased 6 country codes (swe, Ned) | Same country written two ways | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 12 | Marked 46 gender values 'X' missing; rows kept | Not explained by either data dictionary; too few to estimate | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 14 | Marked 326 impossible birth years missing (age under 10 or over 90); 8 then refilled by the same-runner fill; rows kept | The race result is valid; the runner's other rows may hold the real birth year | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 13 | Same-runner fill: 25,526 of 588,136 missing birth years copied from the same Athlete ID's other rows (one agreed value, age 10 to 90); the rest stay missing; rows kept | Recovers a real recorded value; no multiple imputation (small share) | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 18 | Created race_id = event name + event dates + standardized distance (84,134 races) | Two races of one event on the same weekend must not be ranked together | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 16 | Found 34,605 rows where one Athlete ID appears twice in one race; kept for race size, ranks and histories; their 97 100-mile rows are left out in step 27 | Their history mixes two people, so their drivers cannot be trusted | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 17 | Created race_size = rows counted in the race (83,203 rows where it differs from the stated number) | Matches the rows the race percentile is computed from | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 19 | Kept Year of event (start year) as the year; event dates left as text (no change) | History uses calendar years, so only the year is needed | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 20 | Created age = year - birth_year | Driver | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 21 | Created prior_ultras: the runner's ultras in earlier calendar years, from all rows | Driver; earlier years only, so a later race is never counted | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 22 | Created prior_100s: same rule, 100-mile rows only | Driver | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 23 | Created race_pct: rank of finish time within race_id (0 to 1, smaller = faster), distance races only | Place in the race; timed races not ranked (runners may stop early by choice) | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 24 | Created avg_past_pct: mean race_pct over earlier calendar years; missing when none; not imputed | Driver; first-timers have no past placing | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 25 | Created top_half = 1 if race_pct <= 0.5, else 0 | Yes/no target | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 26 | Created female = 1 for F, 0 for M, missing otherwise | Gender as a number for the regressions | 7,461,145 | 7,461,145 | scripts/13_clean.py |
| 27 | Kept the 100-mile rows (190,921) minus the 97 shared-ID rows | The analysis rows; drivers were built from all rows first | 7,461,145 | 190,824 | scripts/13_clean.py |
