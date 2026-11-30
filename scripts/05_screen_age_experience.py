"""Step 2d: correlation screen with AGE and EXPERIENCE built in memory. READ ONLY.

Age and prior-race counts are not columns in the raw data, so this script calculates
them temporarily, the same way 03 converted finish time to seconds. The raw file is
not changed, nothing is saved, and no rows are removed. Unusual values are counted
and reported, not deleted.

Average speed is left out on purpose: it is calculated from finish time
(distance / time), so it would be "the same thing recorded twice".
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

# --- Same temporary conversions as 03 ---
t = (df["Athlete performance"].str.strip()
     .str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float))
finish_time_sec = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]

d = df["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
event_distance_mi = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
is_100 = (event_distance_mi >= 99) & (event_distance_mi <= 101)

gender_f = df["Athlete gender"].map({"F": 1, "M": 0}).astype(float)

# --- NEW 1: Age at the race = year of event - year of birth ---
age = df["Year of event"] - df["Athlete year of birth"]
print("Age at race (all rows):")
print(f"  calculated: {age.notna().sum():,}   missing (no birth year): {age.isna().sum():,}")
print(f"  youngest: {age.min():.0f}   oldest: {age.max():.0f}   median: {age.median():.0f}")
print(f"  under 16: {(age < 16).sum():,}   over 85: {(age > 85).sum():,}   (counted, NOT removed)")

# --- NEW 2: Experience = races the same athlete finished in EARLIER calendar years ---
# Races in the same year are not counted as "prior", because many event dates are
# incomplete (e.g. "00.00.1995"), so the order within a year is not reliable.
keys = [df["Athlete ID"], df["Year of event"]]
races_per_year = df.groupby(keys).size()               # races per athlete per year
hundreds_per_year = is_100.groupby(keys).sum()          # 100-milers per athlete per year
# Running total per athlete (years in order), minus the current year = earlier years only.
prior_all = races_per_year.groupby(level=0).cumsum() - races_per_year
prior_100 = hundreds_per_year.groupby(level=0).cumsum() - hundreds_per_year
row_keys = pd.MultiIndex.from_arrays(keys)
prior_ultras = pd.Series(prior_all.reindex(row_keys).to_numpy(), index=df.index, dtype=float)
prior_100s = pd.Series(prior_100.reindex(row_keys).to_numpy(), index=df.index, dtype=float)
print("\nPrior ultras finished in earlier years (all rows):")
print(f"  0 (first year in the data): {(prior_ultras == 0).sum():,}   "
      f"median: {prior_ultras.median():.0f}   most: {prior_ultras.max():.0f}")

# --- Under-24 target (100-mile races only), same as 03 ---
under_24 = (finish_time_sec < 24 * 3600).astype(float).where(is_100 & finish_time_sec.notna())

screen = pd.DataFrame({
    "Finish time (sec)": finish_time_sec,
    "Under 24h (1=yes)": under_24,
    "Age at race": age,
    "Prior ultras (earlier yrs)": prior_ultras,
    "Prior 100-milers (earlier yrs)": prior_100s,
    "Year of event": df["Year of event"],
    "Event number of finishers": df["Event number of finishers"],
    "Athlete year of birth": df["Athlete year of birth"],
    "Gender (F=1, M=0)": gender_f,
})[is_100]   # temporary view of 100-mile rows; the data itself is unchanged

targets = ["Finish time (sec)", "Under 24h (1=yes)"]
print("\n" + "=" * 90)
print(f"SCREEN C - 100-MILE RACES (99-101 mi) WITH AGE AND EXPERIENCE: {len(screen):,} rows")
print("=" * 90)
corr = screen.corr()
present = screen.notna().astype(int)
pair_n = present.T @ present
print("\nCorrelation matrix (rounded to 2 decimals):")
print(corr.round(2).to_string())

for target in targets:
    others = corr[target].drop(targets)
    order = others.abs().sort_values(ascending=False).index
    print(f"\nAll correlations with {target}, strongest first:")
    print(pd.DataFrame({"correlation": others[order].round(2),
                        "rows used": pair_n.loc[order, target]}).to_string())

# --- Group checks: does the target change across groups of age and experience? ---
age_groups = pd.cut(screen["Age at race"], [0, 29, 39, 49, 59, 69, 200],
                    labels=["under 30", "30-39", "40-49", "50-59", "60-69", "70+"])
exp_groups = pd.cut(screen["Prior ultras (earlier yrs)"], [-1, 0, 2, 5, 10, 20, 10000],
                    labels=["0", "1-2", "3-5", "6-10", "11-20", "21+"])
h100_groups = pd.cut(screen["Prior 100-milers (earlier yrs)"], [-1, 0, 1, 2, 4, 10000],
                     labels=["0", "1", "2", "3-4", "5+"])

for name, groups in [("age", age_groups), ("prior ultras", exp_groups),
                     ("prior 100-milers", h100_groups)]:
    check = screen.groupby(groups, observed=True).agg(
        count=("Under 24h (1=yes)", "size"),
        mean_finish_hours=("Finish time (sec)", lambda s: s.mean() / 3600),
        share_under_24h=("Under 24h (1=yes)", "mean"))
    print(f"\nCheck: 100-mile results by groups of {name}:")
    print(check.round(3).to_string())
