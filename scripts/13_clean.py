"""Step 13 (course Prompt 5.3): carry out the approved cleaning plan.

Reads the raw file, applies only the 29 steps Justin approved (documentation/cleaning_plan.md,
prompt log Entries 36-54), and writes data/processed/hundred_mile_finishes.csv.

Safety rules built in:
- The raw file is only read, never changed.
- After each step it prints rows before and after.
- Each step's count is compared with the count the plan predicted (EXPECTED below). If any count
  differs, the script STOPS before writing anything, and says which step and by how much.
- Only when every check passes does it write the processed file and documentation/wrangling_log.md.

Order (as the plan says): exact copies are removed first (step 15), then split rows (step 28); all
drivers are built from all remaining rows; step 29 (100-mile times under 11 hours) comes right after
step 9; the 100-mile rows are kept last (steps 7 and 27).
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"
OUT = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
LOG = ROOT / "documentation" / "wrangling_log.md"
SCRIPT = "scripts/13_clean.py"
KM_TO_MILES = 0.621371

# Counts the plan predicted (documentation/cleaning_plan.md, the script 12 run after steps 28 and 29 were added).
EXPECTED = {
    "15 extra copies removed": 50,
    "28 split rows removed": 190327,
    "28 split 100-mile rows": 7280,
    "5 distance spellings changed": 4047,
    "6 distance races": 6690188,
    "6 timed races": 483783,
    "6 other formats": 95794,
    "7 100-mile rows": 183641,
    "9 zero times": 228,
    "10 time + km": 1107,
    "29 100-mile times under 11 hours": 4,
    "11 country codes": 6,
    "12 gender X": 46,
    "13 missing birth year": 586002,
    "13 filled": 25414,
    "14 impossible ages": 322,
    "14 filled": 8,
    "16 shared-ID rows": 33835,
    "16 shared-ID 100-mile rows": 97,
    "17 rows where size differs": 83039,
    "18 races": 80227,
    "21 final rows with 0 prior ultras": 11986,
    "22 final rows with 0 prior 100s": 81144,
    "24 final rows with no past percentile": 12914,
    "25 final rows top half": 90791,
    "26 final rows female": 34771,
    "27 final rows": 183544,
}

log = []          # one row per step for the wrangling log
problems = []     # counts that differ from the plan


def f(x):
    return f"{int(x):,}"


def record(step, what, why, before, after):
    log.append([step, what, why, f(before), f(after), SCRIPT])
    print(f"Step {step}: {what} | rows {f(before)} -> {f(after)}")


def check(key, actual):
    expected = EXPECTED[key]
    actual = int(actual)
    if expected is None:
        problems.append(f"{key}: plan count not filled in yet (got {f(actual)})")
    elif actual != expected:
        problems.append(f"{key}: plan said {f(expected)}, got {f(actual)} (difference {actual - expected:+,})")


# ---------------------------------------------------------------- read
df = pd.read_csv(RAW, low_memory=False)
N_RAW = len(df)
print(f"Raw file: {f(N_RAW)} rows, {df.shape[1]} columns")

# ---------------------------------------------------------------- step 15 (FIRST): exact copies
n = len(df)
extra = df.duplicated(keep="first")
check("15 extra copies removed", extra.sum())
df = df[~extra].reset_index(drop=True)
record(15, f"Dropped {f(extra.sum())} extra exact copies (identical in all 13 columns), kept one of each",
       "A copy would count one race twice in a runner's history and in the race ranks", n, len(df))

# ---------------------------------------------------------------- step 28: split rows (right after step 15)
SPLIT_EXTRA = ["Taipei 24hr Ultra Marathon - 100mi (TPE)", "Taipei 48hr Ultra Marathon - 100mi (TPE)",
               "6 Days UMF - 100 Miles (ITA)", "6 Days UMF - 100mi (ITA)",
               "6 Days UMF Summer Edition - 100 miles (ITA)", "6 Days UMF Winter Edition - 100 mi (ITA)"]
low = df["Event name"].str.lower()
split = ((low.str.contains("split", regex=False) & ~low.str.contains("cloudsplitter|wood splitter", regex=True))
         | df["Event name"].isin(SPLIT_EXTRA))
d = (df["Event distance/length"].astype("string").str.strip().str.lower().str.replace(" ", "", regex=False)
     .str.replace(r"(?<=\d)k$", "km", regex=True).str.extract(r"^(\d+(?:\.\d+)?)(km|mi)$"))
d_mi = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
check("28 split rows removed", split.sum())
check("28 split 100-mile rows", (split & d_mi.between(99, 101)).sum())
n = len(df)
df = df[~split].reset_index(drop=True)
removed_28 = n - len(df)
record(28, f"Removed {f(removed_28)} split rows: times taken partway through a longer timed race (event name "
           "contains 'split', except Cloudsplitter 100 and the Wood Splitter races, plus 2 Taipei and 4 '6 Days UMF' names)",
       "Not races of their own; most split runners also have the full timed race, so keeping them double-counts "
       "events in runners' histories", n, len(df))

# ---------------------------------------------------------------- step 1: rename
n = len(df)
df = df.rename(columns={
    "Year of event": "year", "Event dates": "event_dates", "Event name": "event_name",
    "Event distance/length": "distance_raw", "Event number of finishers": "n_finishers_stated",
    "Athlete performance": "performance_raw", "Athlete club": "club", "Athlete country": "country",
    "Athlete year of birth": "birth_year", "Athlete gender": "gender", "Athlete age category": "age_category",
    "Athlete average speed": "avg_speed_raw", "Athlete ID": "athlete_id"})
record(1, "Renamed the 13 columns to short names", "Easier to use in code; the codebook keeps the original names",
       n, len(df))

# ---------------------------------------------------------------- steps 2-4: drop columns
for step, col, why in [(2, "club", "Privacy (sometimes holds a person's name); not used"),
                       (3, "avg_speed_raw", "Speed = distance / time, so it would leak the target"),
                       (4, "age_category", "Rougher copy of birth year; not used")]:
    df = df.drop(columns=col)
    record(step, f"Dropped column {col}", why, len(df), len(df))

# ---------------------------------------------------------------- step 5: distance spellings
std = (df["distance_raw"].astype("string").str.strip().str.lower().str.replace(" ", "", regex=False)
       .str.replace(r"(?<=\d)k$", "km", regex=True))
parts = std.str.extract(r"^(\d+(?:\.\d+)?)(km|mi)$")
is_distance = parts[0].notna()
is_timed = std.str.fullmatch(r"\d+(\.\d+)?(h|d)").fillna(False).astype(bool)
changed = df["distance_raw"].notna() & (std != df["distance_raw"]) & (is_distance | is_timed)
check("5 distance spellings changed", changed.sum())
df["distance_raw"] = df["distance_raw"].where(~(is_distance | is_timed), std)   # stage-race text left as written
record(5, f"Standardized {f(changed.sum())} distance spellings (trim, lower case, 'k' = 'km'); stage-race text left as written",
       "Same race type was written several ways; decides which rows are 100-mile", len(df), len(df))

# ---------------------------------------------------------------- step 6: distance_mi and race_kind
num = parts[0].astype(float)
df["distance_mi"] = num.where(parts[1] == "mi", num * KM_TO_MILES)
df["race_kind"] = pd.Series("other", index=df.index).where(~is_distance, "distance").where(~is_timed, "timed")
df.loc[df["distance_raw"].isna(), "race_kind"] = pd.NA
check("6 distance races", (df["race_kind"] == "distance").sum())
check("6 timed races", (df["race_kind"] == "timed").sum())
check("6 other formats", (df["race_kind"] == "other").sum())
record(6, "Created distance_mi (km x 0.621371 for km) and race_kind (distance / timed / other)",
       "Needed to find 100-mile races written in km", len(df), len(df))

# ---------------------------------------------------------------- step 7: define the 100-mile rows (kept in step 27)
is100 = df["distance_mi"].between(99, 101)
check("7 100-mile rows", is100.sum())
record(7, f"Defined 100-mile rows: 99 to 101 miles ({f(is100.sum())} rows); applied in step 27",
       "161 km is 100 miles; one mile either way allows for rounding", len(df), len(df))

# ---------------------------------------------------------------- step 8: finish_hours
t = df["performance_raw"].astype("string").str.strip().str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float)
secs = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
df["finish_hours"] = (secs / 3600).where(df["race_kind"] == "distance")
record(8, "Created finish_hours from the time (days + h:mm:ss), distance races only",
       "My numeric target", len(df), len(df))

# ---------------------------------------------------------------- step 9: zero times
zero = secs == 0
check("9 zero times", zero.sum())
df.loc[zero, "finish_hours"] = pd.NA
record(9, f"Marked {f(zero.sum())} zero finish times missing; rows kept",
       "0:00:00 h is not a real finish; the race still counts in the runner's history", len(df), len(df))

# ---------------------------------------------------------------- step 29: 100-mile times under 11 hours
too_fast = df["distance_mi"].between(99, 101) & (df["finish_hours"] < 11)
check("29 100-mile times under 11 hours", too_fast.sum())
df.loc[too_fast, "finish_hours"] = pd.NA
record(29, f"Marked {f(too_fast.sum())} 100-mile finish times under 11 hours missing; rows kept",
       "Faster than the fastest 100 miles ever run (about 11 hours); no maximum set", len(df), len(df))

# ---------------------------------------------------------------- step 10: time + km
time_km = df["performance_raw"].astype("string").str.strip().str.fullmatch(r"\d+:\d{2}:\d{2} km").fillna(False).astype(bool)
check("10 time + km", time_km.sum())
df.loc[time_km, "performance_raw"] = pd.NA
record(10, f"Marked {f(time_km.sum())} performances written as time + 'km' missing; rows kept",
       "Neither a time nor a distance", len(df), len(df))

# ---------------------------------------------------------------- step 11: country codes
lower = df["country"].notna() & (df["country"] != df["country"].str.upper())
check("11 country codes", lower.sum())
df["country"] = df["country"].str.upper()
record(11, f"Upper-cased {f(lower.sum())} country codes (swe, Ned)", "Same country written two ways", len(df), len(df))

# ---------------------------------------------------------------- step 12: gender X
gx = df["gender"] == "X"
check("12 gender X", gx.sum())
df.loc[gx, "gender"] = pd.NA
record(12, f"Marked {f(gx.sum())} gender values 'X' missing; rows kept",
       "Not explained by either data dictionary; too few to estimate", len(df), len(df))

# ---------------------------------------------------------------- step 14 then 13: impossible ages, then same-runner fill
age_raw = df["year"] - df["birth_year"]
bad = (age_raw < 10) | (age_raw > 90)
missing_before = df["birth_year"].isna()
check("14 impossible ages", bad.sum())
check("13 missing birth year", missing_before.sum())
df.loc[bad, "birth_year"] = pd.NA
n_distinct = df["birth_year"].groupby(df["athlete_id"]).transform("nunique")
the_value = df["birth_year"].groupby(df["athlete_id"]).transform("max")
fillable = df["birth_year"].isna() & (n_distinct == 1) & (df["year"] - the_value).between(10, 90)
check("13 filled", (fillable & missing_before).sum())
check("14 filled", (fillable & bad).sum())
df["birth_year"] = df["birth_year"].where(~fillable, the_value)
record(14, f"Marked {f(bad.sum())} impossible birth years missing (age under 10 or over 90); "
           f"{f((fillable & bad).sum())} then refilled by the same-runner fill; rows kept",
       "The race result is valid; the runner's other rows may hold the real birth year", len(df), len(df))
record(13, f"Same-runner fill: {f((fillable & missing_before).sum())} of {f(missing_before.sum())} missing birth years "
           f"copied from the same Athlete ID's other rows (one agreed value, age 10 to 90); the rest stay missing; rows kept",
       "Recovers a real recorded value; no multiple imputation (small share)", len(df), len(df))

# ---------------------------------------------------------------- step 18: race_id (needed by steps 16 and 17)
df["race_id"] = df["event_name"] + " | " + df["event_dates"] + " | " + std.fillna("")   # same key as the plan
check("18 races", df["race_id"].nunique())
record(18, f"Created race_id = event name + event dates + standardized distance ({f(df['race_id'].nunique())} races)",
       "Two races of one event on the same weekend must not be ranked together", len(df), len(df))

# ---------------------------------------------------------------- step 16: shared IDs (left out in step 27)
shared = df.duplicated(["athlete_id", "race_id"], keep=False)
check("16 shared-ID rows", shared.sum())
check("16 shared-ID 100-mile rows", (shared & is100).sum())
record(16, f"Found {f(shared.sum())} rows where one Athlete ID appears twice in one race; kept for race size, ranks "
           f"and histories; their {f((shared & is100).sum())} 100-mile rows are left out in step 27",
       "Their history mixes two people, so their drivers cannot be trusted", len(df), len(df))

# ---------------------------------------------------------------- step 17: race_size
df["race_size"] = df.groupby("race_id")["athlete_id"].transform("size")
differs = df["race_size"] != df["n_finishers_stated"]
check("17 rows where size differs", differs.sum())
record(17, f"Created race_size = rows counted in the race ({f(differs.sum())} rows where it differs from the stated number)",
       "Matches the rows the race percentile is computed from", len(df), len(df))

# ---------------------------------------------------------------- step 19: dates across New Year
record(19, "Kept Year of event (start year) as the year; event dates left as text (no change)",
       "History uses calendar years, so only the year is needed", len(df), len(df))

# ---------------------------------------------------------------- step 20: age
df["age"] = df["year"] - df["birth_year"]
record(20, "Created age = year - birth_year", "Driver", len(df), len(df))

# ---------------------------------------------------------------- steps 21-24: history (earlier calendar years only)
keys = [df["athlete_id"], df["year"]]
row_keys = pd.MultiIndex.from_arrays(keys)


def earlier_years(per_year):
    """Sum over the runner's EARLIER calendar years, put back on each row."""
    prior = per_year.groupby(level=0).cumsum() - per_year
    return pd.Series(prior.reindex(row_keys).to_numpy(), index=df.index, dtype=float)


df["race_pct"] = df["finish_hours"].where(df["race_kind"] == "distance").groupby(df["race_id"]).rank(pct=True)
df["prior_ultras"] = earlier_years(df.groupby(keys).size())
df["prior_100s"] = earlier_years(is100.groupby(keys).sum())
pct_sum = earlier_years(df["race_pct"].fillna(0).groupby(keys).sum())
pct_n = earlier_years(df["race_pct"].notna().groupby(keys).sum())
df["avg_past_pct"] = (pct_sum / pct_n).where(pct_n > 0).round(10)   # rounding removes tiny computer error, e.g. 1.0000000000000002 (approved 2026-12-06)
final = is100 & ~shared
check("21 final rows with 0 prior ultras", (final & (df["prior_ultras"] == 0)).sum())
check("22 final rows with 0 prior 100s", (final & (df["prior_100s"] == 0)).sum())
check("24 final rows with no past percentile", (final & df["avg_past_pct"].isna()).sum())
record(21, "Created prior_ultras: the runner's ultras in earlier calendar years, from all rows",
       "Driver; earlier years only, so a later race is never counted", len(df), len(df))
record(22, "Created prior_100s: same rule, 100-mile rows only", "Driver", len(df), len(df))
record(23, "Created race_pct: rank of finish time within race_id (0 to 1, smaller = faster), distance races only",
       "Place in the race; timed races not ranked (runners may stop early by choice)", len(df), len(df))
record(24, "Created avg_past_pct: mean race_pct over earlier calendar years, rounded to 10 decimal places; missing when none; not imputed",
       "Driver; first-timers have no past placing", len(df), len(df))

# ---------------------------------------------------------------- steps 25-26
df["top_half"] = (df["race_pct"] <= 0.5).astype("Int64").where(df["race_pct"].notna())
df["female"] = df["gender"].map({"F": 1, "M": 0}).astype("Int64")
check("25 final rows top half", (final & (df["top_half"] == 1)).sum())
check("26 final rows female", (final & (df["female"] == 1)).sum())
record(25, "Created top_half = 1 if race_pct <= 0.5, else 0", "Yes/no target", len(df), len(df))
record(26, "Created female = 1 for F, 0 for M, missing otherwise", "Gender as a number for the regressions", len(df), len(df))

# ---------------------------------------------------------------- step 27: keep the 100-mile rows
n = len(df)
out = df[final].reset_index(drop=True)
check("27 final rows", len(out))
record(27, f"Kept the 100-mile rows ({f(is100.sum())}) minus the {f((shared & is100).sum())} shared-ID rows",
       "The analysis rows; drivers were built from all rows first", n, len(out))

# ---------------------------------------------------------------- stop if anything differs from the plan
if problems:
    print("\nSTOPPED: these counts differ from the plan. Nothing was written.")
    for p in problems:
        print("  - " + p)
    sys.exit(1)

# ---------------------------------------------------------------- accounting
removed = N_RAW - len(out)
by_step = {15: extra.sum(), 28: removed_28, 27: n - len(out)}
print(f"\nAccounting: raw {f(N_RAW)} - step 15 {f(by_step[15])} - step 28 {f(by_step[28])} - step 27 {f(by_step[27])} = {f(N_RAW - sum(by_step.values()))}; "
      f"processed file {f(len(out))}; {'MATCH' if N_RAW - sum(by_step.values()) == len(out) else 'DOES NOT MATCH'}")

# ---------------------------------------------------------------- write
cols = ["athlete_id", "race_id", "year", "event_dates", "event_name", "distance_raw", "distance_mi", "race_kind",
        "n_finishers_stated", "race_size", "performance_raw", "finish_hours", "race_pct", "top_half",
        "country", "gender", "female", "birth_year", "age", "prior_ultras", "prior_100s", "avg_past_pct"]
OUT.parent.mkdir(parents=True, exist_ok=True)
out[cols].to_csv(OUT, index=False)
print(f"Wrote {OUT.relative_to(ROOT)}: {f(len(out))} rows, {len(cols)} columns, {OUT.stat().st_size / 1e6:.1f} MB")

lines = ["# Wrangling log", "",
         f"Written by {SCRIPT} (course Prompt 5.3); rerun the script instead of editing. Steps are listed in the "
         "order they are applied (exact copies first, then split rows, 100-mile rows kept last). Raw file: "
         f"{f(N_RAW)} rows; processed file: {f(len(out))} rows.", "",
         "| Step | What changed | Why | Rows before | Rows after | Script |", "|---|---|---|---|---|---|"]
lines += ["| " + " | ".join(str(x).replace("|", "/") for x in row) + " |" for row in log]
LOG.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Wrote {LOG.relative_to(ROOT)} ({len(log)} steps)")
