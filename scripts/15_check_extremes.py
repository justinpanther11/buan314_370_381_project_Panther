"""Step 15 (course Prompt 5.4, follow-up): look at the extreme values in the processed file,
so Justin can choose a minimum and maximum for finish_hours (and judge prior_ultras).

Read only: prints counts and example rows; changes nothing and saves nothing.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"

df = pd.read_csv(DATA, low_memory=False)
n = len(df)
h = df["finish_hours"]
race_median = h.groupby(df["race_id"]).transform("median")
pd.set_option("display.width", 220)
pd.set_option("display.max_colwidth", 70)

print(f"Rows: {n:,}\n")
print("1. finish_hours at selected percentiles (share of rows at or below the value):")
for q in [0.0001, 0.001, 0.01, 0.05, 0.5, 0.95, 0.99, 0.999, 0.9999]:
    print(f"   {q:>7.2%}: {h.quantile(q):7.2f} hours")

print("\n2. Rows below or above possible boundaries (count, share of all rows):")
for cut in [8, 10, 11, 12, 14]:
    k = (h < cut).sum()
    print(f"   under {cut:>3} hours: {k:>6,} ({k / n:.3%})")
for cut in [48, 60, 72, 96, 120]:
    k = (h > cut).sum()
    print(f"   over  {cut:>3} hours: {k:>6,} ({k / n:.3%})")

show = ["finish_hours", "race_median_hours", "race_size", "year", "distance_raw", "event_name"]
view = df.assign(race_median_hours=race_median.round(2))
print("\n3. The 10 fastest rows, with their race's median finish time:")
print(view.nsmallest(10, "finish_hours")[show].to_string(index=False))
print("\n4. The 10 slowest rows, with their race's median finish time:")
print(view.nlargest(10, "finish_hours")[show].to_string(index=False))

races = df.groupby("race_id").agg(fastest=("finish_hours", "min"), median=("finish_hours", "median"),
                                  slowest=("finish_hours", "max"), rows=("finish_hours", "size"))
print(f"\n5. Races ({len(races):,} in all) whose MEDIAN finisher is under 15 hours "
      f"(a whole race that fast may be a wrong distance label): {(races['median'] < 15).sum():,} races, "
      f"{races.loc[races['median'] < 15, 'rows'].sum():,} rows")
print(races[races["median"] < 15].sort_values("median").head(10).round(2).to_string())
print(f"\n6. Races whose median finisher is over 48 hours: {(races['median'] > 48).sum():,} races, "
      f"{races.loc[races['median'] > 48, 'rows'].sum():,} rows")
print(races[races["median"] > 48].sort_values("median", ascending=False).head(10).round(2).to_string())

p = df["prior_ultras"]
print("\n7. prior_ultras at selected percentiles:")
for q in [0.5, 0.9, 0.99, 0.999, 1.0]:
    print(f"   {q:>6.1%}: {p.quantile(q):,.0f}")
for cut in [100, 200, 500]:
    k = (p > cut).sum()
    print(f"   rows with more than {cut} prior ultras: {k:,} ({k / n:.3%}) from {df.loc[p > cut, 'athlete_id'].nunique():,} IDs")
