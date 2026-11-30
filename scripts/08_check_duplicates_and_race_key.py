"""Step 2g: look at the duplicated identifiers, and redo the target screen with distance
in the race key. READ ONLY.

Nothing is dropped, cleaned or saved. Duplicated rows are only counted and shown;
they stay in the data for every calculation below.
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

# Same temporary conversions as before.
t = (df["Athlete performance"].str.strip()
     .str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float))
finish_time_sec = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
d = df["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
event_distance_mi = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
is_100 = (event_distance_mi >= 99) & (event_distance_mi <= 101)

# =====================================================================
# PART A. What do the duplicated identifiers look like?
# =====================================================================
key = ["Athlete ID", "Event name", "Event dates"]
in_dup = df.duplicated(subset=key, keep=False)          # True for every row in a repeated group
dups = df[in_dup]
groups = dups.groupby(key, sort=False)
print("PART A. DUPLICATED IDENTIFIERS (Athlete ID + Event name + Event dates)")
print(f"Rows involved: {in_dup.sum():,} in {groups.ngroups:,} groups")
print("\nHow many rows per group:")
print(groups.size().value_counts().sort_index().to_string())

# Within each repeated group, which columns differ?
print("\nGroups where this column has MORE THAN ONE value (i.e., the rows differ):")
for col in ["Athlete performance", "Event distance/length", "Athlete year of birth",
            "Athlete gender", "Athlete country", "Athlete club", "Athlete age category"]:
    differs = (groups[col].nunique(dropna=False) > 1).sum()
    print(f"  {col:<24} {differs:>7,} of {groups.ngroups:,} groups")
all_same = (groups.nunique(dropna=False).max(axis=1) == 1).sum()
print(f"Groups where every column is identical (exact copies): {all_same:,}")

print(f"\nDuplicated rows that are in 100-mile races (99-101 mi): {(in_dup & is_100).sum():,} "
      f"of {is_100.sum():,} 100-mile rows")
print("\nEvents with the most duplicated rows:")
print(dups["Event name"].value_counts().head(10).to_string())
print("\nTimed vs distance races among duplicated rows (time format = distance race):")
print(f"  finish time in time format: {finish_time_sec[in_dup].notna().sum():,}   "
      f"other (e.g. km covered in timed races): {finish_time_sec[in_dup].isna().sum():,}")

print("\nFirst three repeated groups in file order (all their rows):")
first_keys = groups.size().index[:3]
for k in first_keys:
    print(dups.set_index(key).loc[[k]].reset_index().to_string(index=False))
    print()

# =====================================================================
# PART B. How many 100-mile rows were ranked together with other distances?
# =====================================================================
print("\nPART B. RACE KEY: name + dates (old) vs name + dates + distance (new)")
race_old = df["Event name"] + " | " + df["Event dates"]
race_new = race_old + " | " + df["Event distance/length"].fillna("")
n_dist = df.groupby(race_old)["Event distance/length"].transform("nunique")
print(f"100-mile rows whose name + dates also held another distance: "
      f"{(is_100 & (n_dist > 1)).sum():,} of {is_100.sum():,}")
print(f"All rows whose name + dates held 2+ distances: {(n_dist > 1).sum():,}")

# =====================================================================
# PART C. Redo the screen from 06 with the NEW race key (duplicates still included).
# =====================================================================
print("\n\nPART C. SCREEN AGAIN WITH THE NEW RACE KEY (100-mile rows)")
race_pct = finish_time_sec.groupby(race_new).rank(pct=True)
gender_f = df["Athlete gender"].map({"F": 1, "M": 0}).astype(float)
age = df["Year of event"] - df["Athlete year of birth"]
keys = [df["Athlete ID"], df["Year of event"]]
row_keys = pd.MultiIndex.from_arrays(keys)


def earlier_years(per_year):
    prior = per_year.groupby(level=0).cumsum() - per_year
    return pd.Series(prior.reindex(row_keys).to_numpy(), index=df.index, dtype=float)


prior_ultras = earlier_years(df.groupby(keys).size())
pct_sum = earlier_years(race_pct.fillna(0).groupby(keys).sum())
pct_n = earlier_years(race_pct.notna().groupby(keys).sum())
prior_avg_pct = (pct_sum / pct_n).where(pct_n > 0)

has_time = finish_time_sec.notna()
targets = pd.DataFrame({
    "Top half of race": (race_pct <= 0.5).astype(float).where(has_time),
    "Finish time (sec)": finish_time_sec,
    "Under 24h": (finish_time_sec < 24 * 3600).astype(float).where(has_time),
})[is_100]
drivers = pd.DataFrame({
    "Age at race": age,
    "Prior ultras (earlier yrs)": prior_ultras,
    "Avg past race percentile": prior_avg_pct,
    "Gender (F=1, M=0)": gender_f,
    "Year of event": df["Year of event"],
    "Event number of finishers": df["Event number of finishers"],
})[is_100]
print(f"Share in top half: {targets['Top half of race'].mean() * 100:.1f}%")
table = pd.DataFrame({tc: drivers.corrwith(targets[tc]) for tc in targets.columns})
print("\nCorrelation of each driver with each target (new race key):")
print(table.round(2).to_string())
print("\nScreen 06 for comparison (old key): top half vs avg past percentile -0.51, vs age -0.17;")
print("finish time vs race size 0.45; under 24h vs avg past percentile -0.33")
