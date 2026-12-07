"""Step 12 (course Prompt 5.2): count the rows each cleaning option would affect, and write the
cleaning plan to documentation/cleaning_plan.md, with Justin's decision on every step.

Report only: carries out no step, drops nothing, saves no data file. Every conversion below
is done in memory to COUNT what an option would touch; the raw file is not changed.

Second version (2026-12-06, prompt log Entries 37-39): adds Justin's decisions, option C
(same-runner fill) to steps 13 and 14, option D to step 16, and counts everything in the
order the cleaning script will use: exact copies removed first (step 15), so all other
counts are on the remaining rows.

Third version (2026-12-06, prompt log Entries 50-54): adds step 28 (remove split rows, done
right after step 15, from ALL rows) and step 29 (100-mile finish times under 11 hours marked
missing). Every other count is after steps 15 and 28.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"
OUT = ROOT / "documentation" / "cleaning_plan.md"
KM_TO_MILES = 0.621371

raw = pd.read_csv(RAW, low_memory=False)
N_RAW = len(raw)
exact_extra = raw.duplicated(keep="first")                        # 2nd, 3rd... copy of an identical row (step 15)
df = raw[~exact_extra].reset_index(drop=True)                     # every later count is after step 15
N = len(df)
f = lambda x: f"{int(x):,}"          # 1234567 -> "1,234,567"

# ---------------------------------------------------------------- distance and race type
def standardize(text):
    return (text.astype("string").str.strip().str.lower().str.replace(" ", "", regex=False)
            .str.replace(r"(?<=\d)k$", "km", regex=True))

def to_miles(text):
    d = text.str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
    num = d[0].astype(float)
    return num.where(d[1] == "mi", num * KM_TO_MILES)

# ---------------------------------------------------------------- step 28: split rows (Justin, 2026-12-06)
# A split is a time taken partway through a longer timed race (e.g. 100 miles inside a 24-hour race).
# Rule: event name contains "split" (any distance), except "Cloudsplitter 100" and the "Wood Splitter" races
# (real races: a 100-mile race, and 4- and 9-hour timed races in Ohio, checked on the web), plus six
# names without the word that Justin decided to treat as splits (Taipei; 6 Days UMF, unconfirmed).
SPLIT_EXTRA = ["Taipei 24hr Ultra Marathon - 100mi (TPE)", "Taipei 48hr Ultra Marathon - 100mi (TPE)",
               "6 Days UMF - 100 Miles (ITA)", "6 Days UMF - 100mi (ITA)",
               "6 Days UMF Summer Edition - 100 miles (ITA)", "6 Days UMF Winter Edition - 100 mi (ITA)"]

def split_mask(names):
    low = names.str.lower()
    return ((low.str.contains("split", regex=False) & ~low.str.contains("cloudsplitter|wood splitter", regex=True))
            | names.isin(SPLIT_EXTRA))

is_split = split_mask(df["Event name"])
split_is100 = is_split & to_miles(standardize(df["Event distance/length"])).between(99, 101)
N_SPLIT, N_SPLIT_100 = is_split.sum(), split_is100.sum()
split_names = df.loc[is_split, "Event name"]
odd = split_names[~split_names.str.lower().str.contains(r"(?:mi|km|miles?|marathon|h|hours?|ore|std)\W*split", regex=True)
                  & ~split_names.isin(SPLIT_EXTRA)].value_counts()
print(f"Step 28 check: {f(N_SPLIT)} split rows in {split_names.nunique():,} event names; "
      f"names where 'split' does not follow a distance or time (please check each):")
for ev, k in odd.items():
    print(f"   {k:>6,}  {ev}")
df = df[~is_split].reset_index(drop=True)                          # every later count is after step 28
N2 = len(df)

dist_raw = df["Event distance/length"]
dist_std = standardize(dist_raw)
extra_100 = to_miles(standardize(raw.loc[exact_extra, "Event distance/length"])).between(99, 101).sum()

mi_raw = to_miles(dist_raw.astype("string").str.strip())
mi_std = to_miles(dist_std)
is_distance = mi_std.notna()
is_timed = dist_std.str.fullmatch(r"\d+(\.\d+)?(h|d)").fillna(False).astype(bool)
is_other = dist_raw.notna() & ~is_distance & ~is_timed          # stage races and other formats
# rows whose distance or time-limit spelling changes (stage-race text is not counted)
spelling_changed = (dist_raw.notna() & (dist_std != dist_raw) & (is_distance | is_timed)).sum()
is100_raw = mi_raw.between(99, 101)
is100 = mi_std.between(99, 101)
exact_100mi_label = (dist_std == "100mi")

# ---------------------------------------------------------------- finish time
perf = df["Athlete performance"].astype("string").str.strip()
t = perf.str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float)
secs = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
zero_time = secs == 0
time_km = perf.str.fullmatch(r"\d+:\d{2}:\d{2} km").fillna(False).astype(bool)
# step 29 (Justin, 2026-12-06): a 100-mile finish under 11 hours is treated as an error (time marked missing)
too_fast = is100 & is_distance & (secs < 11 * 3600) & ~zero_time
secs_clean = secs.where(~zero_time & ~too_fast)                   # zero and too-fast times treated as missing
km_covered = perf.str.extract(r"^([\d.]+)\s*km$")[0].astype(float)

# ---------------------------------------------------------------- people
age = df["Year of event"] - df["Athlete year of birth"]
age_bad = (age < 10) | (age > 90)                                 # includes born after the race
yob_missing = df["Athlete year of birth"].isna()
gender_x = df["Athlete gender"] == "X"
country_lower = df["Athlete country"].notna() & (df["Athlete country"] != df["Athlete country"].str.upper())

# Same-runner fill (steps 13 and 14, option C): impossible birth years are marked missing first.
# A missing birth year is filled only if the same Athlete ID has exactly ONE distinct valid birth
# year in its other rows, and the filled value gives an age of 10 to 90 in this race.
yob = df["Athlete year of birth"].where(~age_bad)
n_distinct = yob.groupby(df["Athlete ID"]).transform("nunique")
the_value = yob.groupby(df["Athlete ID"]).transform("max")           # the one value, when n_distinct == 1
fill_age = df["Year of event"] - the_value
fillable = yob.isna() & (n_distinct == 1) & fill_age.between(10, 90)
age_final = (df["Year of event"] - yob.where(~fillable, the_value))  # age after steps 13, 14 and the fill

# ---------------------------------------------------------------- duplicates and races
race_key = df["Event name"] + " | " + df["Event dates"] + " | " + dist_std.fillna("")
key_dup = race_key.to_frame("r").assign(a=df["Athlete ID"]).duplicated(["a", "r"], keep=False)
counted = race_key.groupby(race_key).transform("size")
size_mismatch = counted != df["Event number of finishers"]

# ---------------------------------------------------------------- engineered drivers (recommended options)
keys = [df["Athlete ID"], df["Year of event"]]
row_keys = pd.MultiIndex.from_arrays(keys)

def earlier_years(per_year):
    prior = per_year.groupby(level=0).cumsum() - per_year
    return pd.Series(prior.reindex(row_keys).to_numpy(), index=df.index, dtype=float)

pct_time = secs_clean.where(is_distance).groupby(race_key).rank(pct=True)   # distance races only: faster = smaller
pct_timed = (-km_covered.where(is_timed)).groupby(race_key).rank(pct=True)   # timed races: farther = smaller
prior_ultras = earlier_years(df.groupby(keys).size())
prior_100s = earlier_years(is100.groupby(keys).sum())
pct_n = earlier_years(pct_time.notna().groupby(keys).sum())
pct_n_b = earlier_years(pct_time.fillna(pct_timed).notna().groupby(keys).sum())
top_half = (pct_time <= 0.5).where(pct_time.notna())

h = is100                                                                     # all 100-mile rows
H = h.sum()
hf = h & ~key_dup                                                             # the final file (step 16 D)
HF = hf.sum()
yrs = df.loc[hf, "Year of event"]

# ---------------------------------------------------------------- the plan
P = []
def step(name, problem, evidence, a, b, c, rec, decision="A", d=""):
    P.append([name, problem, evidence, a, b, c, d, rec, decision])

step("Rename columns", "Long names with spaces and slashes are hard to use in code",
     "13 columns, e.g. 'Event distance/length'",
     "A. Rename to short names: year, event_dates, event_name, distance_raw, n_finishers_stated, performance_raw, "
     "club, country, birth_year, gender, age_category, avg_speed_raw, athlete_id (13 columns, 0 rows)",
     "B. Keep the original names (0 columns)", "",
     "A. Short names make every later script easier to read; the codebook keeps the original names")
step("Athlete club", "Sometimes holds a person's name (privacy); not one of my variables",
     f"Missing in {f(df['Athlete club'].isna().sum())} rows (37.88%)",
     f"A. Drop the column ({f(N)} values removed)", "B. Keep it (0)", "",
     "A. Privacy, and the repository is public")
step("Athlete average speed", "Not a driver; it is distance / time, so it would repeat the target",
     f"Above 20 km/h: {f((pd.to_numeric(df['Athlete average speed'], errors='coerce') > 20).sum())}; "
     f"0 or below: {f((pd.to_numeric(df['Athlete average speed'], errors='coerce') <= 0).sum())}; "
     f"not a number: {f((df['Athlete average speed'].notna() & pd.to_numeric(df['Athlete average speed'], errors='coerce').isna()).sum())}",
     f"A. Drop the column ({f(N)} values removed)",
     "B. Keep it, convert to a number, mark impossible values missing", "",
     "A. Using it would leak the answer into the drivers, and its errors then do not matter")
step("Athlete age category", "Repeats birth year in coarser form",
     f"Missing in {f(df['Athlete age category'].isna().sum())} rows",
     f"A. Drop the column ({f(N)} values)", "B. Keep it for checking age (0)", "",
     "A. Age from birth year is more exact; nothing in my analysis uses the category")
step("Distance spellings", "Same race type written several ways (50Km, '50km ', 105k)",
     f"{f(spelling_changed)} rows; audit check #11",
     f"A. Standardize: trim spaces, lower case, 'k' at the end read as 'km' ({f(spelling_changed)} rows changed)",
     "B. Leave as written (0)", "",
     f"A. It decides which rows count as 100-mile: 100-mile rows go from {f(is100_raw.sum())} to {f(H)}")
step("Distance as a number (new variable distance_mi)", "Distance is text; timed and stage races mixed in",
     f"Distance races: {f(is_distance.sum())}; timed (h, d): {f(is_timed.sum())}; "
     f"stage and other formats: {f(is_other.sum())}; missing: {f(dist_raw.isna().sum())}",
     f"A. Create distance_mi (miles) and race_kind (distance / timed / other); other formats get distance_mi missing "
     f"({f(is_other.sum() + dist_raw.isna().sum())} rows missing)",
     "B. Keep only the text and pick 100-mile races by label", "",
     "A. Needed to find 100-mile races written in km (e.g. 161km)")
step("Which rows are 100-mile races", "Define the analysis rows",
     f"99 to 101 miles: {f(H)} rows; labelled exactly '100mi': {f(exact_100mi_label.sum())}",
     f"A. 99 to 101 miles, after step 5 ({f(H)} rows; step 16 D leaves {f(H - HF)} of them out of the final file)",
     f"B. Only the label '100mi' ({f(exact_100mi_label.sum())} rows)", "",
     "A. Same rule as the screens; 161km races are 100-mile races. Done LAST, after all drivers are built")
step("Finish time (new variable finish_hours)", "Performance is text; distance races hold a time",
     f"Time format: {f(secs.notna().sum())} rows; 100-mile rows without a readable time: {f((h & secs.isna()).sum())}",
     "A. Create finish_hours from the time (days + h:mm:ss) for distance races; missing for timed races",
     "B. Keep the text only", "", "A. It is my numeric target")
step("Zero finish times", "0:00:00 h cannot be a real finish",
     f"All rows: {f(zero_time.sum())}; in 100-mile rows: {f((h & zero_time).sum())}",
     f"A. Keep the rows, mark finish time missing ({f(zero_time.sum())} values)",
     f"B. Drop the rows ({f(zero_time.sum())} rows; {f((h & zero_time).sum())} of them 100-mile)", "",
     "A. They still count as an ultra in the runner's history; a zero would rank first in its race otherwise")
step("Performance written as time + 'km'", "Neither a time nor a distance",
     f"All rows: {f(time_km.sum())}; in 100-mile rows: {f((h & time_km).sum())}",
     f"A. Keep the rows, mark performance missing ({f(time_km.sum())} values)",
     f"B. Drop the rows ({f(time_km.sum())})", "",
     "A. Same reason as zero times")
step("Country codes in lower case", "'swe' and 'Ned'",
     f"{f(country_lower.sum())} rows", f"A. Upper case ({f(country_lower.sum())} values)", "B. Leave (0)", "",
     "A. Harmless fix")
step("Gender X", "Not explained by either data dictionary",
     f"All rows: {f(gender_x.sum())}; in 100-mile rows: {f((h & gender_x).sum())}",
     f"A. Keep the rows, mark gender missing ({f(gender_x.sum())} values)",
     f"B. Drop the rows ({f(gender_x.sum())})",
     "C. Keep X as a third category",
     "A. Too few to estimate; keeping the row keeps the runner's other races in the history")
fill13, fill14 = fillable & yob_missing, fillable & age_bad
step("Missing birth year", "Age cannot be computed",
     f"All rows: {f(yob_missing.sum())}; in 100-mile rows: {f((h & yob_missing).sum())}; "
     f"same-runner fill would recover {f(fill13.sum())} (100-mile final file: {f((hf & fill13).sum())})",
     f"A. Keep the rows; age stays missing ({f(yob_missing.sum())} rows)",
     f"B. Drop the rows ({f(yob_missing.sum())}; {f((h & yob_missing).sum())} of them 100-mile)",
     f"C. Keep the rows; same-runner fill: copy the birth year from the same Athlete ID's other rows when they "
     f"agree on one value and the age is 10 to 90 ({f(fill13.sum())} filled); the rest stay missing",
     "C. Recovers a real recorded value, not a guess; the rest stay missing (small share; models report their row count). "
     "Updated after discussion, prompt log Entries 37-39",
     "C (same-runner fill; leftover ages stay missing; no multiple imputation)",
     "D. Multiple imputation of the leftover ages")
step("Impossible ages", "Age under 10 or over 90 (birth year 1193; born after the race)",
     f"All rows: {f(age_bad.sum())}; in 100-mile rows: {f((h & age_bad).sum())}; "
     f"same-runner fill would recover {f(fill14.sum())}",
     f"A. Keep the rows, mark birth year and age missing ({f(age_bad.sum())} values)",
     f"B. Drop the rows ({f(age_bad.sum())})",
     f"C. Mark missing as in A, then the same-runner fill of step 13 ({f(fill14.sum())} filled)",
     "C. The race result is still valid, and the runner's other rows may hold the real birth year", "C")
step("Exact copies", "Identical rows, all 13 columns",
     f"Extra copies: {f(exact_extra.sum())} (all rows); in 100-mile rows: {f(extra_100)}",
     f"A. Drop the extra copies, keep one of each ({f(exact_extra.sum())} rows removed: {f(N_RAW)} to {f(N)})",
     "B. Keep them (0)", "",
     "A. A copy would count one race twice in prior ultras and in the race ranks. Done FIRST")
step("Same Athlete ID twice in one race, different data", "One ID seems to cover more than one person",
     f"All rows: {f(key_dup.sum())}; in 100-mile rows: {f((h & key_dup).sum())}",
     f"A. Keep all rows and add a flag column shared_id_flag ({f(key_dup.sum())} rows flagged)",
     f"B. Drop all those rows ({f(key_dup.sum())})",
     "C. Keep the first row of each group, drop the rest",
     rec="D. Other runners' ranks stay correct; the shared rows' histories mix two people, so their drivers cannot be "
         "trusted; the final identifier is unique. Updated after discussion, prompt log Entries 37-39",
     decision="D",
     d=f"D. Keep all rows while race sizes, ranks and histories are built; leave them out of the final 100-mile file "
       f"in step 27 ({f((h & key_dup).sum())} 100-mile rows left out)")
step("Race size", "Stated finishers differ from the rows in the race",
     f"Rows in races where they differ: {f(size_mismatch.sum())}; 100-mile: {f((h & size_mismatch).sum())}",
     "A. New variable race_size = rows counted in the race; keep the stated number as is",
     "B. Use the stated number of finishers", "",
     "A. Matches the rows the race percentile is computed from")
step("Race identifier (new variable race_id)", "A race is name + dates + distance",
     f"{f(race_key.nunique())} races; {f(race_key[h].nunique())} 100-mile races",
     "A. Create race_id from event name + event dates + standardized distance",
     "B. Name + dates only", "", "A. Without distance, two races of one event were ranked together (Entry 20)")
step("Event dates across New Year", "Year in dates differs from Year of event",
     "9,180 rows (audit #20), e.g. 31.12.2018-01.01.2019",
     "A. Use Year of event (the start year) everywhere; leave dates as text (0 changed)",
     "B. Parse start and end dates into date columns", "",
     "A. Prior history uses earlier calendar years only, so the year is all that is needed")
step("Age (new variable age)", "Driver",
     f"Final-file rows with an age after steps 13-14: {f((hf & age_final.notna()).sum())} of {f(HF)}; "
     f"still missing: {f((hf & age_final.isna()).sum())}",
     "A. age = year - birth_year", "B. Use age category midpoints", "", "A. More exact")
step("Prior ultras (new variable prior_ultras)", "Driver: the runner's ultras in earlier calendar years, all distances",
     f"Final-file rows with 0 prior ultras: {f((hf & (prior_ultras == 0)).sum())}",
     "A. Count from ALL rows, earlier calendar years only", "B. Include earlier races in the same year", "",
     "A. Same-year order is unknown for some races; avoids counting later races")
step("Prior 100-milers (new variable prior_100s)", "Driver",
     f"Final-file rows with 0 prior 100-milers: {f((hf & (prior_100s == 0)).sum())}",
     "A. Same rule as prior ultras, counting only 100-mile rows", "B. Leave this driver out", "", "A. It is in my statement")
step("Race percentile (new variable race_pct)", "Place in the race, 0 = fastest, 1 = slowest",
     f"Distance races with a time: {f(pct_time.notna().sum())} rows; timed races not ranked: "
     f"{f((pct_time.isna() & pct_timed.notna()).sum())}",
     "A. Rank finish time within race_id, distance races only",
     "B. Also rank timed races by distance covered (farther = better)", "",
     "A. Same as the screens; B is possible if I want more history")
step("Average past percentile (new variable avg_past_pct)", "Driver; missing for a runner with no earlier ranked race",
     f"Final-file rows with no earlier ranked race: {f((hf & (pct_n == 0)).sum())} under A; "
     f"{f((hf & (pct_n_b == 0)).sum())} under step 23 B",
     f"A. Keep the rows, avg_past_pct missing ({f((hf & (pct_n == 0)).sum())} rows)",
     f"B. Drop those rows ({f((hf & (pct_n == 0)).sum())})",
     "C. Fill with 0.5 (the middle)",
     "A. First-timers are real 100-mile results; the model uses complete rows and reports the count")
step("Top half (new variable top_half)", "Yes/no target",
     f"Final-file rows with a percentile: {f(top_half[hf].notna().sum())}; share yes: {top_half[hf].mean():.1%} "
     f"({f(top_half[hf].sum())} of {f(top_half[hf].notna().sum())})",
     "A. 1 if race_pct <= 0.5, else 0", "B. Top quarter instead", "", "A. It is my yes/no target")
step("Female (new variable female)", "Gender as a number for the regressions",
     f"Final-file rows: F {f((hf & (df['Athlete gender'] == 'F')).sum())}, M {f((hf & (df['Athlete gender'] == 'M')).sum())}",
     "A. female = 1 for F, 0 for M, missing otherwise", "B. male = 1", "", "A. Either works; A reads naturally")
step("Keep the 100-mile rows and save", "Analysis file data/processed/",
     f"Rows: {f(HF)} = {f(H)} 100-mile rows after steps 15 and 28, minus {f(H - HF)} shared-ID rows (step 16 D); "
     f"years {int(yrs.min())} to {int(yrs.max())}",
     f"A. Keep the 100-mile rows not left out by step 16 ({f(HF)}), save data/processed/hundred_mile_finishes.csv",
     "B. Also save the all-ultras file with the drivers", "",
     "A. One analysis file; the script rebuilds everything from raw")

step("Split rows (done right after step 15)", "A time taken partway through a longer timed race "
     "(e.g. 100 miles inside a 24-hour or 6-day race), not a race of its own; 88% of 100-mile split runners also "
     "have the full timed race on the same dates, so the event would count twice in prior_ultras (script 16)",
     f"All rows: {f(N_SPLIT)} (event name contains 'split', except Cloudsplitter 100 and the Wood Splitter races, plus 2 Taipei and 4 "
     f"6 Days UMF names); 100-mile rows: {f(N_SPLIT_100)}",
     f"A. Remove from ALL rows, so they leave the analysis file and the runners' histories ({f(N_SPLIT)} rows: "
     f"{f(N)} to {f(N2)})",
     "B. Remove from the final file only (histories still count them)", "C. Keep them and note it",
     "A. They are not 100-mile races, and keeping them double-counts events in prior_ultras. "
     "Decided after scripts 15 and 16 and a web search (prompt log Entries 50-54); 6 Days UMF could not be confirmed")
step("100-mile finish times under 11 hours", "Faster than the fastest 100 miles ever run (about 11 hours)",
     f"100-mile rows: {f(too_fast.sum())} (e.g. 5.70 h in a race whose median is 25.88 h)",
     f"A. Keep the rows, mark finish time missing ({f(too_fast.sum())} values); no race_pct or top_half for them",
     f"B. Drop the rows ({f(too_fast.sum())})", "C. No minimum",
     "A. Same reason as zero times; no maximum is set, because the slowest times after step 28 come from real, "
     "hard races (Entries 50-54)")

# ---------------------------------------------------------------- write
cols = ["#", "Step", "Problem or need", "Evidence (counts)", "Option A", "Option B", "Option C", "Option D",
        "Recommended and why", "My decision"]
lines = ["# Cleaning plan with my decisions (nothing carried out yet)", "",
         f"Written by scripts/12_cleaning_plan_counts.py (course Prompts 5.2 and 5.3). Raw file: {f(N_RAW)} rows. "
         "Counts say how many rows or values each option would affect. Order: exact copies removed first (step 15), "
         f"then split rows (step 28), so every other count is on the remaining {f(N2)} rows; step 29 comes right "
         "after step 9; drivers built from ALL those rows; the 100-mile "
         "rows kept last (step 27). Decisions: Justin, 2026-12-06 (prompt log Entries 37-54).", "",
         "Notes for Justin, not decisions: my descriptive statement says 1870 to 2022 and a 3-variable key; "
         f"the 100-mile rows run {int(yrs.min())} to {int(yrs.max())}, and the race key now has 4 parts "
         "(Athlete ID + name + dates + distance).", "",
         "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
for i, row in enumerate(P, 1):
    lines.append("| " + " | ".join([str(i)] + [str(x).replace("|", "/") for x in row]) + " |")
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
for i, row in enumerate(P, 1):
    print(f"{i:>2}. {row[0]} [decision {row[-1]}]: {row[2]}")
print(f"\nWrote {OUT.relative_to(ROOT)}")
