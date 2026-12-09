"""Course Prompt 6.3, checks for sub-question 10 (finish times by decade).

Table A (check 3, plus recorded finishers): for each decade, the fast end (10th percentile),
the median and the slow end (90th percentile) of finish time, next to the finishers recorded,
the number of races and the median finishers per race.
  If the fast end stays about flat while the median rises, the field widened.
  If both rise, the whole field got slower.

Table B (check 1, same events): the same median by decade, but only for events (same event name)
that held a 100-mile race in at least 4 of the 5 decades from the 1980s to the 2020s.
  If times still rise within these same events, a change in the mix of races is not the reason.
  Note: an event that changed its name counts as two events, so it may be left out.

Numbers only. Reads the processed data; changes no data. Saves two tables to output/tables.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "output" / "tables"
SMALL = 30
RECENT = ["1980s", "1990s", "2000s", "2010s", "2020s"]

df = pd.read_csv(DATA, usecols=["year", "race_id", "event_name", "race_size", "finish_hours"])
df["decade"] = (df["year"] // 10 * 10).astype(int).astype(str) + "s"
pd.set_option("display.width", 250)


def by_decade(data):
    g = data.groupby("decade")
    t = pd.DataFrame({
        "Finishers recorded (rows)": g.size(),
        "Races": g["race_id"].nunique(),
        "Median finishers per race": data.drop_duplicates("race_id").groupby("decade")["race_size"].median(),
        "Rows with a finish time": g["finish_hours"].count(),
        "Fast end: 10th percentile (h)": g["finish_hours"].quantile(0.10),
        "Median (h)": g["finish_hours"].median(),
        "Slow end: 90th percentile (h)": g["finish_hours"].quantile(0.90),
    }).reset_index().rename(columns={"decade": "Decade"})
    t["Small group"] = t["Rows with a finish time"].map(lambda n: f"FLAG: fewer than {SMALL} rows" if n < SMALL else "")
    return t.round(2)


# Table A: every race
a = by_decade(df)

# Table B: only events held in at least 4 of the 5 recent decades
recent = df[df["decade"].isin(RECENT)]
decades_per_event = recent.groupby("event_name")["decade"].nunique()
same_events = decades_per_event[decades_per_event >= 4].index
b = by_decade(recent[recent["event_name"].isin(same_events)])
b.insert(1, "Events in this table", recent[recent["event_name"].isin(same_events)].groupby("decade")["event_name"].nunique().values)

for t, name in [(a, "q10_check3_fast_end_and_finishers_by_decade"), (b, "q10_check1_same_events_by_decade")]:
    t.to_csv(OUT / f"{name}.csv", index=False)
    print(f"\n=== {name}  (saved to output/tables/{name}.csv)")
    print(t.to_string(index=False))
print(f"\nEvents held in at least 4 of the 5 decades 1980s-2020s: {len(same_events)}")
print("   " + "; ".join(sorted(same_events)))
