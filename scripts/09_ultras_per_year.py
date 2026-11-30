"""Step 2h: how many ultras do runners finish per year? Is 5 a sensible cap? READ ONLY.

Counts and averages only. Nothing is dropped, cleaned or saved.
Note: some Athlete IDs may cover two people (see Entry 20), which can raise a few counts.
"""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES.csv"
KM_TO_MILES = 0.621371

pd.set_option("display.width", 250)

print("Loading... (this may take a minute)")
df = pd.read_csv(CSV_FILE, low_memory=False)
print(f"Rows loaded: {len(df):,}\n")

# Same temporary conversions as before.
t = (df["Athlete performance"].str.strip()
     .str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float))
finish_hours = (t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]) / 3600
d = df["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
miles = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
is_100 = (miles >= 99) & (miles <= 101)

# --- 1. Ultras finished per athlete per calendar year (every row counts as one ultra) ---
keys = [df["Athlete ID"], df["Year of event"]]
per_year = df.groupby(keys).size()
print("1. ULTRAS FINISHED PER ATHLETE PER YEAR (each athlete-year with at least one ultra)")
print(f"   athlete-years: {len(per_year):,}")
print(f"   average: {per_year.mean():.2f}   median: {per_year.median():.0f}   most: {per_year.max():,}")
bands = pd.cut(per_year, [0, 1, 2, 3, 4, 5, 7, 10, 20, 100000],
               labels=["1", "2", "3", "4", "5", "6-7", "8-10", "11-20", "21+"])
share = bands.value_counts(normalize=True).sort_index() * 100
print("   share of athlete-years by number of ultras:")
print((share.round(1).astype(str) + "%").to_string())
print(f"   athlete-years with MORE than 5 ultras: {(per_year > 5).mean() * 100:.1f}%")

# --- 2. Distance: average race distance and total race miles per athlete per year ---
# Timed races (6h, 24h...) have no distance in miles here, so they are left out of the miles.
miles_known = miles.notna()
print(f"\n2. DISTANCE (rows with a distance in km/mi: {miles_known.sum():,}; "
      f"timed or other: {(~miles_known).sum():,})")
print(f"   average race distance (all rows with a distance): {miles.mean():.1f} miles; "
      f"median {miles.median():.1f}")
total_miles = miles.groupby(keys).sum(min_count=1)
print(f"   race miles per athlete per year: average {total_miles.mean():.1f}, "
      f"median {total_miles.median():.1f}")

# --- 3. 100-mile finishes: ultras in the PREVIOUS calendar year, and how they did ---
# Top half uses the race key with distance (name + dates + distance), as fixed in Entry 20.
race = df["Event name"] + " | " + df["Event dates"] + " | " + df["Event distance/length"].fillna("")
top_half = (finish_hours.groupby(race).rank(pct=True) <= 0.5).astype(float).where(finish_hours.notna())
prev_keys = pd.MultiIndex.from_arrays([df["Athlete ID"], df["Year of event"] - 1])
ultras_prev_year = pd.Series(per_year.reindex(prev_keys).fillna(0).to_numpy(), index=df.index)

h = pd.DataFrame({"ultras_prev_year": ultras_prev_year, "finish_hours": finish_hours,
                  "top_half": top_half})[is_100]
print("\n3. 100-MILE FINISHES BY ULTRAS FINISHED IN THE PREVIOUS CALENDAR YEAR")
print(f"   100-mile rows: {len(h):,}   average ultras the year before: {h['ultras_prev_year'].mean():.2f}"
      f"   median: {h['ultras_prev_year'].median():.0f}")
groups = pd.cut(h["ultras_prev_year"], [-1, 0, 1, 2, 3, 4, 5, 7, 10, 100000],
                labels=["0", "1", "2", "3", "4", "5", "6-7", "8-10", "11+"])
check = h.groupby(groups, observed=True).agg(
    count=("finish_hours", "size"),
    mean_finish_hours=("finish_hours", "mean"),
    share_top_half=("top_half", "mean"))
print(check.round(3).to_string())
