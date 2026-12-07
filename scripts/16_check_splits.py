"""Step 16 (course Prompt 5.4, follow-up): count the "100mi split" rows exactly.

A split is a time taken at the 100-mile mark inside a longer timed race (24 hours, 6 days...),
not a 100-mile race of its own. This script finds them, lists every event name it caught so
Justin can check each one, and shows what the file would look like without them.

Read only: prints counts and lists; changes nothing and saves nothing.
"""

import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"

SPLIT = r"split|zwischenzeit|intermediate|en route"                                  # words for a split time
TIMED = r"\b\d+\s*(?:h|hrs?|hours?|ore|std|stunden|heures|uur|timer)\b|\b\d+\s*(?:days?|jours|tage|dni)\b"

df = pd.read_csv(DATA, low_memory=False)
n = len(df)
name = df["event_name"].str.lower()
is_split = name.str.contains(SPLIT, regex=True)
is_timed_name = name.str.contains(TIMED, regex=True)

print(f"Rows in the processed file: {n:,}; races: {df['race_id'].nunique():,}\n")
print(f"1. Rows whose event name has a split word ({SPLIT}): {is_split.sum():,} ({is_split.mean():.2%}), "
      f"in {df.loc[is_split, 'race_id'].nunique():,} races and {df.loc[is_split, 'event_name'].nunique():,} event names")
for word in ["split", "zwischenzeit", "intermediate", "en route"]:
    k = name.str.contains(word, regex=False).sum()
    print(f"   '{word}': {k:,} rows")

print("\n2. Every event name caught in 1, with rows (check that each really is a split):")
caught = df.loc[is_split, "event_name"].value_counts()
for ev, k in caught.items():
    print(f"   {k:>5,}  {ev}")

print("\n3. Possible misses: event names that sound like a timed race (24 hours, 6 days...) but have no split word:")
miss = df.loc[is_timed_name & ~is_split, "event_name"].value_counts()
print(f"   {miss.sum():,} rows in {len(miss):,} event names")
for ev, k in miss.items():
    print(f"   {k:>5,}  {ev}")

print("\n4. finish_hours with and without the split rows (rows from 1 only):")
for label, part in [("all rows", df), ("without splits", df[~is_split]), ("splits only", df[is_split])]:
    h = part["finish_hours"]
    print(f"   {label:<15} rows {len(part):>7,}; min {h.min():6.2f}; median {h.median():6.2f}; max {h.max():6.2f}; "
          f"under 11 h {(h < 11).sum():>3,}; over 48 h {(h > 48).sum():>5,}; over 96 h {(h > 96).sum():>2,}")

# 5. Does a split runner also have the full timed race in the data? Then the event would be counted
#    twice in prior_ultras (once as the timed race, once as the 100-mile split).
raw = pd.read_csv(RAW, usecols=["Event name", "Event dates", "Athlete ID"], low_memory=False).drop_duplicates()
split_rows = df.loc[is_split, ["athlete_id", "event_dates"]].drop_duplicates()
same_dates = raw.merge(split_rows, left_on=["Athlete ID", "Event dates"], right_on=["athlete_id", "event_dates"])
other = same_dates[~same_dates["Event name"].str.lower().str.contains(SPLIT, regex=True)]
pairs = other[["athlete_id", "event_dates"]].drop_duplicates()
print(f"\n5. Split rows whose runner ALSO has another, non-split race on the same dates in the full data: "
      f"{len(pairs):,} of {len(split_rows):,} runner-date pairs")
print("   Examples (runner's other race on the same dates):")
print(other.head(5).to_string(index=False))
