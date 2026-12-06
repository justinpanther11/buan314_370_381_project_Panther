"""Check (course Prompt 4.2 follow-up): settle three UNVERIFIED fields of the provenance record.

  #4  Do the rows include runners who did not finish?
  #5  Which period does the file cover: 1798-2022 (description) or 1900-2023 (Metadata panel)?
  #6  Are the years 1987-1995, added in version 2, now complete?

Read-only: changes nothing, drops nothing, saves no data file.
"""

from pathlib import Path

import pandas as pd

RAW = Path(__file__).resolve().parent.parent / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"

cols = ["Year of event", "Event dates", "Event name", "Event distance/length",
        "Event number of finishers", "Athlete performance"]
df = pd.read_csv(RAW, usecols=cols, low_memory=False)
print(f"Rows read: {len(df):,}\n")

# --- #4: rows per race compared with the race's stated number of finishers ---
race = ["Event name", "Event dates", "Event distance/length"]
per_race = df.groupby(race).agg(rows=("Event name", "size"),
                                finishers=("Event number of finishers", "first"))
n_races = len(per_race)
same = (per_race["rows"] == per_race["finishers"]).sum()
fewer = (per_race["rows"] < per_race["finishers"]).sum()
more = (per_race["rows"] > per_race["finishers"]).sum()
print("#4  Rows per race vs 'Event number of finishers'")
print(f"    Races: {n_races:,}")
print(f"    Rows equal finishers: {same:,} ({same / n_races:.1%})")
print(f"    Fewer rows than finishers: {fewer:,} ({fewer / n_races:.1%})")
print(f"    More rows than finishers: {more:,} ({more / n_races:.1%})")

perf = df["Athlete performance"].astype(str).str.strip()
is_time = perf.str.match(r"^(\d+d )?\d+:\d{2}:\d{2} h$")
is_dist = perf.str.match(r"^[\d.]+ ?(km|mi)$")
other = perf[~is_time & ~is_dist]
print(f"    Performance written as a time: {is_time.sum():,}; as a distance: {is_dist.sum():,}; "
      f"neither: {len(other):,}")
print("    Most common 'neither' values (could show DNF or similar):")
print(other.value_counts().head(10).to_string())

# --- #5: period covered ---
years = df["Year of event"]
print("\n#5  Period covered")
print(f"    Earliest year: {years.min()}; latest year: {years.max()}")
print(f"    Rows before 1900: {(years < 1900).sum():,}; rows in 2023 or later: {(years >= 2023).sum():,}")
print("    The ten earliest years and their row counts:")
print(years.value_counts().sort_index().head(10).to_string())

# --- #6: records per year around the years added in version 2 ---
print("\n#6  Rows per year, 1980-2002")
print(years[(years >= 1980) & (years <= 2002)].value_counts().sort_index().to_string())
