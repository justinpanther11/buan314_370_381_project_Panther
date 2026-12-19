"""
Check for the explorer in docs/index.html (course Prompt 11.4, Verify).

Recomputes, straight from the processed data, what the explorer's table and one
bar should show for three choices of the two menus. It does not read the page,
the page's data block or output/tables/explorer_summary.csv, so it is an
independent check of what the page shows.

Reads only the processed data and changes nothing.
Run:  py scripts/29_explorer_check.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"

df = pd.read_csv(DATA, low_memory=False, usecols=["age", "prior_ultras", "avg_past_pct",
                                                   "finish_hours", "top_half"])
df = df[df["finish_hours"].notna()]          # finishes with a finish time, as in the explorer

# the menu choices, written as plain ranges (age and prior ultras are whole numbers)
AGE = {"under 30": (0, 29), "30-39": (30, 39), "40-49": (40, 49), "50-59": (50, 59), "60+": (60, 999)}
PRIOR = {"0": (0, 0), "1-4": (1, 4), "5-9": (5, 9), "10-24": (10, 24), "25-49": (25, 49), "50+": (50, 99999)}

CHOICES = [("40-49", "10-24", (0.3, 0.4)),       # (age group, prior ultras, one bar to read)
           ("under 30", "25-49", (0.1, 0.2)),
           ("60+", "0", None)]                    # 0 prior ultras: only the Missing bar


def summary(rows):
    known = rows["top_half"].dropna()
    return (f"median finish time {rows['finish_hours'].median():.2f} h; "
            f"top half {int(known.sum()):,} of {len(known):,} ({100 * known.mean():.2f}%); "
            f"race finishes {len(rows):,}")


print("All finishers:", summary(df))
for age, prior, bar in CHOICES:
    a0, a1 = AGE[age]
    p0, p1 = PRIOR[prior]
    pick = df[df["age"].between(a0, a1) & df["prior_ultras"].between(p0, p1)]
    print(f"\nAge group {age}, prior ultras {prior}:")
    print("  table:", summary(pick))
    if bar:
        lo, hi = bar
        # tenths include their upper edge, and the first tenth also includes 0 (as in 24_explorer_table.py)
        in_bar = pick[(pick["avg_past_pct"] > lo) & (pick["avg_past_pct"] <= hi)]
        print(f"  bar {lo:.1f}-{hi:.1f}: median {in_bar['finish_hours'].median():.2f} h, n = {len(in_bar):,}")
    missing = pick[pick["avg_past_pct"].isna()]
    print(f"  Missing bar: median {missing['finish_hours'].median():.2f} h, n = {len(missing):,}")
    print(f"  bars with finishes other than Missing: {int(pick['avg_past_pct'].notna().sum()):,} finishes")
