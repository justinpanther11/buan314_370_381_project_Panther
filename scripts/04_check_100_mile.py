"""Step 2c: how much data would a 100-mile-only project have? READ ONLY.

Counts only. Nothing is filtered out of the data, changed or saved.
"""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES.csv"
KM_TO_MILES = 0.621371

pd.set_option("display.width", 250)

print("Loading... (this may take a minute)")
df = pd.read_csv(CSV_FILE, low_memory=False)
print(f"All rows in the raw data: {len(df):,}\n")

# 1. How is a 100-mile race written? List every distance between 95 and 105 miles.
dist_text = df["Event distance/length"].str.strip()
d = dist_text.str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
miles = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
near_100 = (miles >= 95) & (miles <= 105)
print("Distances between 95 and 105 miles, as written in the data:")
print(dist_text[near_100].value_counts().to_string())

# 2. Working definition of "100-mile race": 99 to 101 miles (covers 100mi, 160km, 161km, 162km).
is_100 = (miles >= 99) & (miles <= 101)
h = df[is_100]
print(f"\nRows in 100-mile races (99-101 mi): {is_100.sum():,} "
      f"({is_100.mean() * 100:.1f}% of all rows)")
print(f"Different races (event name + date): {h.groupby(['Event name', 'Event dates']).ngroups:,}")
print(f"Different athletes: {h['Athlete ID'].nunique():,}")
print(f"Years covered: {h['Year of event'].min()} to {h['Year of event'].max()}")
print(f"Missing year of birth: {h['Athlete year of birth'].isna().sum():,} "
      f"({h['Athlete year of birth'].isna().mean() * 100:.1f}%)")

print("\nRows by decade:")
print((h["Year of event"] // 10 * 10).value_counts().sort_index().to_string())

# 3. Finish times in those races: how many are under 24 hours?
t = h["Athlete performance"].str.strip().str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float)
hours = t[0].fillna(0) * 24 + t[1] + t[2] / 60 + t[3] / 3600
print(f"\nFinish times in time format: {hours.notna().sum():,}  (not in time format: {hours.isna().sum():,})")
under_24 = (hours < 24).sum()
print(f"Under 24 hours (yes): {under_24:,} ({under_24 / hours.notna().sum() * 100:.1f}%)")
print(f"24 hours or more (no): {(hours >= 24).sum():,} ({(hours >= 24).sum() / hours.notna().sum() * 100:.1f}%)")
print(f"Median finish time: {hours.median():.2f} hours")
