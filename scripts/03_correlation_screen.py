"""Step 2b: first correlation screen (course Prompt 2.3). READ ONLY.

Runs the screen twice: (A) all races, (B) 100-mile races only (99-101 miles).
All conversions happen in memory for this screen only. The raw file is not changed,
nothing is saved, and no rows are removed from the data. A value that cannot be
converted becomes "missing" in the temporary column; its row stays in the data.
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

# --- Temporary columns (in memory only) ---

# Finish time -> seconds. Only values shaped like "4:51:39 h" (optionally "2d 4:51:39 h").
perf = df["Athlete performance"].str.strip()
t = perf.str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float)
finish_time_sec = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
print(f"Finish time: {finish_time_sec.notna().sum():,} converted to seconds; "
      f"{finish_time_sec.isna().sum():,} not in time format (kept, marked missing)")
print("  Most common endings of values NOT in time format:")
print(perf[finish_time_sec.isna()].str.extract(r"([A-Za-z]+)\s*$")[0]
      .value_counts(dropna=False).head(5).to_string())

# Event distance -> miles. Only values shaped like "50km" or "100mi".
d = df["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
event_distance_mi = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
print(f"\nEvent distance: {event_distance_mi.notna().sum():,} converted to miles; "
      f"{event_distance_mi.isna().sum():,} not plain km/mi (kept, marked missing)")

# Average speed: text -> number, exactly as written (no unit change).
avg_speed = pd.to_numeric(df["Athlete average speed"], errors="coerce")
print(f"\nAverage speed: {avg_speed.notna().sum():,} converted to numbers; "
      f"{avg_speed.isna().sum():,} could not be")

# Gender: F = 1, M = 0, anything else missing.
print("\nAthlete gender values as recorded:")
print(df["Athlete gender"].value_counts(dropna=False).to_string())
gender_f = df["Athlete gender"].map({"F": 1, "M": 0}).astype(float)

# Yes-or-no target: finished a 100-mile race in under 24 hours (1 = yes, 0 = no).
is_100 = (event_distance_mi >= 99) & (event_distance_mi <= 101)
under_24 = (finish_time_sec < 24 * 3600).astype(float).where(is_100 & finish_time_sec.notna())

screen_all = pd.DataFrame({
    "Finish time (sec)": finish_time_sec,
    "Under 24h (1=yes)": under_24,
    "Event distance (mi)": event_distance_mi,
    "Average speed (as recorded)": avg_speed,
    "Year of event": df["Year of event"],
    "Event number of finishers": df["Event number of finishers"],
    "Athlete year of birth": df["Athlete year of birth"],
    "Gender (F=1, M=0)": gender_f,
})


def run_screen(screen, label, targets):
    print("\n" + "=" * 90)
    print(f"SCREEN {label}: {len(screen):,} rows")
    print("=" * 90)
    corr = screen.corr()  # each pair uses only rows where both values are present
    present = screen.notna().astype(int)
    pair_n = present.T @ present  # rows used for each pair
    print("\nCorrelation matrix (rounded to 2 decimals):")
    print(corr.round(2).to_string())
    for target in targets:
        top = corr[target].drop(targets).abs().sort_values(ascending=False).head(5).index
        print(f"\nStrongest correlations with {target}:")
        print(pd.DataFrame({"correlation": corr.loc[top, target].round(2),
                            "rows used": pair_n.loc[top, target]}).to_string())
        # Check the strongest one with group averages of the target.
        best = top[0]
        pair = screen[[best, target]].dropna()
        if pair[best].nunique() > 10:
            groups = pd.qcut(pair[best], 10, duplicates="drop")
        else:
            groups = pair[best]
        check = pair.groupby(groups, observed=True)[target].agg(["count", "mean"])
        if target == "Finish time (sec)":
            check["mean"] = check["mean"] / 3600
            check = check.rename(columns={"mean": "mean finish time (hours)"})
        else:
            check = check.rename(columns={"mean": "share under 24h"})
        print(f"\n  Check: average {target} across groups of {best}:")
        print(check.round(3).to_string())


# Screen A: all races. "Under 24h" only exists for 100-mile races, so it is left out here.
run_screen(screen_all.drop(columns="Under 24h (1=yes)"), "A - ALL RACES", ["Finish time (sec)"])

# Screen B: 100-mile races only (a temporary view; the data itself is unchanged).
run_screen(screen_all[is_100], "B - 100-MILE RACES (99-101 mi)",
           ["Finish time (sec)", "Under 24h (1=yes)"])
