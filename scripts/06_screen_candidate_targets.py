"""Step 2e: test several candidate targets against the 0.2 bar. READ ONLY.

Same rules as 03-05: everything is calculated in memory, the raw file is not changed,
nothing is saved, and no rows are removed. Screened on 100-mile races (99-101 mi).
Average speed is left out (it is calculated from finish time).

Candidate yes-or-no targets (1 = yes, 0 = no):
  - Under 24 hours            (the current target, for comparison)
  - Under 30 hours
  - Top half of their race    (faster than at least half the finishers in the same race)
  - Top quarter of their race
Candidate numeric target (alongside finish time):
  - Race percentile           (0 = fastest in the race, 1 = slowest)
"""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES.csv"
KM_TO_MILES = 0.621371

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 250)

print("Loading... (this may take a minute)")
df = pd.read_csv(CSV_FILE, low_memory=False)
print(f"Rows loaded: {len(df):,}\n")

# --- Same temporary conversions as 03-05 ---
t = (df["Athlete performance"].str.strip()
     .str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float))
finish_time_sec = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
d = df["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
event_distance_mi = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
is_100 = (event_distance_mi >= 99) & (event_distance_mi <= 101)
gender_f = df["Athlete gender"].map({"F": 1, "M": 0}).astype(float)
age = df["Year of event"] - df["Athlete year of birth"]

# --- NEW: place within the race, as a percentile ---
# One race = same event name + same event dates. Finishers are ranked by finish time;
# pct = rank / number ranked, so the fastest is near 0 and the slowest is 1.
# Results that are distances (timed races) have no finish time, so no percentile.
race = df["Event name"] + " | " + df["Event dates"]
race_pct = finish_time_sec.groupby(race).rank(pct=True)
print(f"Race percentile calculated for {race_pct.notna().sum():,} rows")

# --- Experience, same as 05: counts from EARLIER calendar years only ---
keys = [df["Athlete ID"], df["Year of event"]]
row_keys = pd.MultiIndex.from_arrays(keys)


def earlier_years(per_year):
    """Running total per athlete over the years, minus the current year, back on every row."""
    prior = per_year.groupby(level=0).cumsum() - per_year
    return pd.Series(prior.reindex(row_keys).to_numpy(), index=df.index, dtype=float)


prior_ultras = earlier_years(df.groupby(keys).size())
prior_100s = earlier_years(is_100.groupby(keys).sum())

# NEW: the athlete's average race percentile in earlier years (past performance).
pct_sum = earlier_years(race_pct.fillna(0).groupby(keys).sum())
pct_n = earlier_years(race_pct.notna().groupby(keys).sum())
prior_avg_pct = (pct_sum / pct_n).where(pct_n > 0)  # missing if no earlier timed results

# --- Candidate targets (only on rows with a finish time) ---
has_time = finish_time_sec.notna()
hours = finish_time_sec / 3600
targets = pd.DataFrame({
    "Under 24h": (hours < 24).astype(float).where(has_time),
    "Under 30h": (hours < 30).astype(float).where(has_time),
    "Top half of race": (race_pct <= 0.5).astype(float).where(has_time),
    "Top quarter of race": (race_pct <= 0.25).astype(float).where(has_time),
    "Finish time (sec)": finish_time_sec,
    "Race percentile (0=fastest)": race_pct,
})
drivers = pd.DataFrame({
    "Age at race": age,
    "Prior ultras (earlier yrs)": prior_ultras,
    "Prior 100-milers (earlier yrs)": prior_100s,
    "Avg past race percentile": prior_avg_pct,
    "Gender (F=1, M=0)": gender_f,
    "Year of event": df["Year of event"],
    "Event number of finishers": df["Event number of finishers"],
})

# Temporary view of the 100-mile rows only; the data itself is unchanged.
tg = targets[is_100]
dv = drivers[is_100]
print(f"\n100-mile rows in this screen: {len(tg):,}")

print("\nShare answering YES for each yes-or-no target (100-mile rows):")
for col in ["Under 24h", "Under 30h", "Top half of race", "Top quarter of race"]:
    print(f"  {col:<22} {tg[col].mean() * 100:5.1f}%   (rows: {tg[col].notna().sum():,})")

# Correlation of every driver with every target (each pair uses rows where both exist).
table = pd.DataFrame({tc: dv.corrwith(tg[tc]) for tc in tg.columns})
print("\nCorrelation of each driver (rows) with each candidate target (columns):")
print(table.round(2).to_string())
print(f"\nRows with an average past race percentile: {dv['Avg past race percentile'].notna().sum():,}")

print("\nDoes each target pass the bar (at least one driver at 0.2 or more, plus or minus)?")
for tc in table.columns:
    best = table[tc].abs().idxmax()
    verdict = "PASSES" if abs(table.loc[best, tc]) >= 0.2 else "does not pass"
    print(f"  {tc:<28} strongest: {best} ({table.loc[best, tc]:.2f})  -> {verdict}")

# --- Group checks for the top-half target ---
groups = {
    "age": pd.cut(dv["Age at race"], [0, 29, 39, 49, 59, 69, 200],
                  labels=["under 30", "30-39", "40-49", "50-59", "60-69", "70+"]),
    "prior ultras": pd.cut(dv["Prior ultras (earlier yrs)"], [-1, 0, 2, 5, 10, 20, 10000],
                           labels=["0", "1-2", "3-5", "6-10", "11-20", "21+"]),
    "avg past race percentile": pd.cut(dv["Avg past race percentile"],
                                       [0, 0.2, 0.4, 0.6, 0.8, 1.0]),
}
for name, g in groups.items():
    check = tg.groupby(g, observed=True).agg(
        count=("Top half of race", "size"),
        share_top_half=("Top half of race", "mean"),
        share_under_24h=("Under 24h", "mean"))
    print(f"\nCheck: 100-mile results by groups of {name}:")
    print(check.round(3).to_string())
