# Data cleaning: talking points for the presentation

Plain-language notes on all 27 cleaning steps, so I can explain each one. Counts come from scripts/12_cleaning_plan_counts.py (documentation/cleaning_plan.md, run 2026-12-06). These are the planned steps, not yet carried out; the cleaning script (Prompt 5.3) will confirm the final counts, and documentation/wrangling_log.md will record rows before and after each step.

Decisions (Justin, 2026-12-06): option A (the recommendation) on steps 1-12, 15 and 17-27; steps 13 and 14 add a same-runner fill (approved); step 16 option D; steps 28 (remove split rows) and 29 (11-hour minimum) added after checking the extremes. Leftover missing ages stay missing (no multiple imputation). All 27 steps are decided.

## The big picture (30-second version)

- The raw file has **7,461,195 rows**: one row per finish in an ultra-marathon, from the DUV results database, 1798 to 2022.
- Three rules: the raw file is never touched, every change happens in a script, and every change is logged with a reason and a row count.
- **Order matters.** All 7.46 million rows get cleaned first, and each runner's history (prior races, past placing) is built from all of them. The 100-mile rows (about 190,922) are kept only at the very end. If I cut to 100-mile races first, I would lose every runner's 50 km and 100 km history.
- **Main approach to bad values: keep the row and mark the bad value as missing.** A race with a bad birth year is still a real race in that runner's history.

## Tidy up the columns

**Step 1. Rename columns** (decision: A)
- 13 columns get short names, for example "Event distance/length" becomes distance_raw.
- Why: names with spaces and slashes are easy to mistype in code. The codebook keeps the original names.
- Affects 13 column names, 0 rows.

**Step 2. Drop Athlete club** (decision: A)
- Why: the club field sometimes holds a person's name, and my repository is public. My analysis does not use it.
- It was also missing in 2,826,524 rows (37.88%).

**Step 3. Drop average speed** (decision: A)
- Why: speed is distance divided by time. Using it to predict finish time would use the answer to predict the answer (called leakage).
- It was also full of errors: 640,405 rows above 20 km/h, 4,134 at 0 or below, 7,676 not numbers. Dropping the column makes those errors irrelevant.

**Step 4. Drop age category** (decision: A)
- Why: it is a rougher copy of birth year (for example M45 = men 45-49). Age from birth year is more exact.
- It was missing in 584,938 rows.

## Fix the text

**Step 5. Standardize distance spellings** (decision: A)
- "50Km", "50km " (trailing space) and "105k" become "50km" and "105km": spaces trimmed, lower case, "k" read as "km".
- 4,047 rows changed.
- Why it matters: it found **64 more 100-mile rows** (190,858 to 190,922) that were spelled differently.

**Step 6. Distance as a number: distance_mi and race_kind** (decision: A)
- Turns text like "161km" into miles (km x 0.621371), and labels each race: distance race 6,840,046 rows; timed race (6h, 24h, 6d...) 524,283; other formats (stage races) 95,813; missing 1,053.
- Why: needed to find 100-mile races written in kilometers.

**Step 7. Which rows are 100-mile races** (decision: A)
- Rule: 99 to 101 miles, after the spelling fix: 190,922 rows. Using only the label "100mi" would give 173,884.
- Why: a 161 km race is a 100-mile race; one mile either way allows for rounding. Applied last (step 27).

**Step 8. Finish time in hours: finish_hours** (decision: A)
- "1d 2:30:00 h" becomes 26.5 hours. 6,933,411 rows have a time; every 100-mile row has a readable time.
- This is my numeric target. Timed races get no finish time, because they record distance, not time.

**Step 11. Country codes in capitals** (decision: A)
- "swe" and "Ned" become SWE and NED: 6 rows.

## Bad values: keep the row, mark the value missing

**Step 9. Zero finish times** (decision: A)
- 0:00:00 h cannot be a real finish. 236 rows in all, 0 in 100-mile rows. The time becomes missing; the row stays.
- Why keep the row: the race still counts in the runner's history, and a zero would otherwise rank first in its race.

**Step 10. Performance written as a time plus "km"** (decision: A)
- Values like "5:30:00 km" are neither a time nor a distance. 1,126 rows, 0 in 100-mile rows. Same handling as step 9.

**Step 12. Gender X** (decision: A)
- Neither data dictionary explains X. 46 rows, 0 in 100-mile rows. Gender becomes missing; the row stays.
- Why not a third category: 46 rows are too few to estimate anything.

**Step 13. Missing birth year** (decision: A, plus same-runner fill)
- 588,161 rows in all; 2,845 of the 100-mile rows (1.5%). The row stays.
- Same-runner fill: if the same Athlete ID has a birth year in its other races, and those races all agree on one birth year, copy it in. This recovers a real recorded value; it is not a guess. If the other races disagree, nothing is filled.
- Whatever cannot be filled stays missing. No multiple imputation: the leftover share is small (at most 1.5% of 100-mile rows), the missing ages are most likely tied to the race and year (older or local races that did not record birth years), and running every model 5 to 20 times would add work without changing much.
- Why keep the rows: dropping them would also drop real races from other runners' rankings. Each model reports how many rows it used.

**Step 14. Impossible ages** (decision: A, plus same-runner fill)
- Age under 10 or over 90, including birth year 1193 and runners "born" after the race. 326 rows in all, 1 in 100-mile rows.
- The impossible birth year is marked missing, then the same-runner fill from step 13 is tried.

## Added after the first clean (steps 28 and 29)

**Step 28. Remove split rows** (decision: A, remove from ALL rows, right after step 15)
- A split is a time taken partway through a longer timed race: for example, the moment a runner passed 100 miles during a 24-hour or 6-day race. It is not a race of its own.
- Found by the event name: about 7,052 100-mile rows say "split" (the 308 rows of "Cloudsplitter 100", a real race, are kept; so are the "Wood Splitter" 4- and 9-hour timed races in Ohio, whose name only happens to contain "split"). Two Taipei names were treated as splits after a web search showed that race has 100-mile splits; four "6 Days UMF" names could not be confirmed, so I treated them as splits too. The final count comes from the rerun.
- Why from all rows: 88% of 100-mile split runners also have the full timed race on the same dates, so keeping the split counted one event twice in prior_ultras.
- Effect: the 137-hour "finishes" (100 miles inside a 6-day race) disappear; the slowest time left is about 82 hours in a real mountain race.

**Step 29. 100-mile finish times under 11 hours** (decision: A, keep the row, mark the time missing)
- The fastest 100 miles ever run is about 11 hours, so a faster time is an error. 4 rows, e.g. 5.70 hours in a race whose median runner took 25.88 hours.
- No maximum: after step 28, long times come from real, hard races (La Misión, Barkley, Yukon Arctic).

## Duplicates

**Step 15. Exact copies** (decision: A, done FIRST)
- Rows identical in all 13 columns: 50 extra copies removed, one kept of each. 1 of them is a 100-mile row.
- Why: a copy would count one race twice in a runner's history and in the race ranking.

**Step 16. Same Athlete ID twice in one race, with different data** (decision: D)
- One ID appears twice in the same race with different details (for example different birth years), so one ID seems to cover two people. 34,587 rows in all, 97 in 100-mile rows.
- Handling: keep all of them while race sizes, placings and histories are built, so every other runner's placing stays correct; leave the 97 out of the final 100-mile file.
- Why: their history mixes two people, so their prior-race counts cannot be trusted. Cost: 97 of 190,922 rows (0.05%). Limitation: an ID shared across different races cannot be detected.

## Build the race-level variables

**Step 17. Race size: race_size** (decision: A)
- race_size = the number of rows in the race. In 10,917 rows the race's stated finisher count differs from the rows; none of them are 100-mile rows.
- Why: it matches the rows the race percentile is computed from.

**Step 18. Race identifier: race_id** (decision: A)
- A race = event name + event dates + distance. 84,134 races, 4,265 of them 100-mile races.
- Why distance is included: one event can hold a 50 km and a 100-mile race on the same weekend; without distance they would be ranked together.

**Step 19. Event dates that cross New Year** (decision: A)
- 9,180 rows have dates like 31.12.2018-01.01.2019, so the year in the dates differs from "Year of event".
- Handling: use Year of event (the start year) everywhere; the dates stay as text.
- Why: runner history uses calendar years, so the year is all that is needed.

## Build my drivers (from ALL rows)

**Step 20. Age: age** (decision: A)
- age = year of the race minus birth year. 188,076 of the 190,922 100-mile rows get an age (before any decision on step 14).

**Step 21. Prior ultras: prior_ultras** (decision: A)
- How many ultras of any distance the runner finished in **earlier calendar years**, counted from all 7.46 million rows.
- Why earlier years only: it guarantees we never count a race that happened later. Some races in the same year cannot be put in order (multi-day races, races on the same weekend). The cost: a race earlier in the same year is not counted.
- 12,387 of the 100-mile rows have 0 prior ultras.

**Step 22. Prior 100-milers: prior_100s** (decision: A)
- Same rule, counting only 100-mile races. 83,990 of the 100-mile rows are the runner's first 100-miler on record.

**Step 23. Race percentile: race_pct** (decision: A)
- Each runner's place in their race from 0 (fastest) to 1 (slowest), by finish time. Distance races only.
- Timed races (6h, 24h...; 524,259 rows) are not ranked. Why: in a timed race runners may stop early by choice (a runner can stop at hour 19 of a 24-hour race and still win), so distance covered mixes ability with other factors. They still count as prior ultras in step 21.

**Step 24. Average past percentile: avg_past_pct** (decision: A)
- The average of the runner's race_pct in earlier years.
- Missing for 13,298 100-mile rows with no earlier ranked race. Not imputed: these runners have no past placing, so the value does not exist; filling it would invent one. Each model reports how many rows it used.

## The targets, gender, and the final file

**Step 25. Top half: top_half** (decision: A)
- 1 if race_pct is 0.5 or less, else 0. My yes/no target. 49.4% yes (94,355 of 190,922).

**Step 26. Female: female** (decision: A)
- 1 for women, 0 for men, so gender can go in a regression. 100-mile rows: 36,505 women (19.1%), 154,417 men (80.9%), of 190,922.

**Step 27. Keep the 100-mile rows and save** (decision: A)
- Keep the rows from step 7 and save data/processed/hundred_mile_finishes.csv: about 190,922 rows (minus the 1 exact copy from step 15), years 1870 to 2022.
- Why last: every driver had to be built from the full history first.
