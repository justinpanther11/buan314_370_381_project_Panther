"""
Summary table for the explorer in the HTML report (course Prompt 7.5,
documentation/interactive_plan.md). One row for every choice of age band x
prior-ultras group x tenth of average past placement, each with an "All"
choice, so the page never needs the 183,544 rows.

Reads only the processed data and changes nothing in it. The bands are the
same as in scripts/23_figures.py (figures 5 and 9).
Run:  py scripts/24_explorer_table.py
"""
from itertools import product
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "output" / "tables" / "explorer_summary.csv"

# Groups with fewer runners than this are marked "small"; the page draws them as an outline only.
# Outline chosen by Justin, December 16, 2026. The cutoff of 30 is a placeholder until he picks one.
SMALL_N = 30

AGE_ORDER = ["under 30", "30-39", "40-49", "50-59", "60+"]
PRIOR_ORDER = ["0", "1-4", "5-9", "10-24", "25-49", "50+"]
TENTH_ORDER = [f"{a / 10:.1f}-{(a + 1) / 10:.1f}" for a in range(10)]

df = pd.read_csv(DATA, low_memory=False, usecols=["age", "prior_ultras", "avg_past_pct",
                                                   "finish_hours", "top_half"])
df = df[df["finish_hours"].notna()]          # the 183,540 finishes with a finish time, as in every figure

df["age_band"] = pd.cut(df["age"], [0, 29.5, 39.5, 49.5, 59.5, np.inf], labels=AGE_ORDER)
df["age_band"] = df["age_band"].cat.add_categories("Age missing").fillna("Age missing")
df["prior_band"] = pd.cut(df["prior_ultras"], [-0.5, 0.5, 4.5, 9.5, 24.5, 49.5, np.inf],
                          labels=PRIOR_ORDER)
df["avg_tenth"] = pd.cut(df["avg_past_pct"], np.linspace(0, 1, 11), include_lowest=True,
                         labels=TENTH_ORDER)
df["avg_tenth"] = df["avg_tenth"].cat.add_categories("Missing").fillna("Missing")

ages = ["All ages"] + AGE_ORDER + ["Age missing"]
priors = ["All"] + PRIOR_ORDER
tenths = ["All"] + TENTH_ORDER + ["Missing"]

rows = []
for age, prior, tenth in product(ages, priors, tenths):
    pick = df
    if age != "All ages":
        pick = pick[pick["age_band"] == age]
    if prior != "All":
        pick = pick[pick["prior_band"] == prior]
    if tenth != "All":
        pick = pick[pick["avg_tenth"] == tenth]
    known = pick["top_half"].dropna()
    rows.append({
        "Age band": age,
        "Prior ultras (group)": prior,
        "Average past placement (tenth)": tenth,
        "Rows": len(pick),
        "Median finish hours": round(pick["finish_hours"].median(), 2) if len(pick) else np.nan,
        "Rows (top half known)": len(known),
        "Rows in the top half": int(known.sum()),
        "Share in the top half (%)": round(100 * known.mean(), 2) if len(known) else np.nan,
        "Small group": len(pick) < SMALL_N,
    })

table = pd.DataFrame(rows)
table.to_csv(OUT, index=False)

print(f"Saved {OUT.relative_to(ROOT)}: {len(table)} rows")
start = table[(table["Age band"] == "All ages") & (table["Prior ultras (group)"] == "All")]
print("\nStarting view (both menus at All); should match figure 5 and the all-finishers numbers:")
print(start.drop(columns=["Age band", "Prior ultras (group)"]).to_string(index=False))
print(f"\nCombinations with no runners: {(table['Rows'] == 0).sum()}")
print(f"Combinations marked small (fewer than {SMALL_N} runners, but at least 1): "
      f"{((table['Rows'] > 0) & table['Small group']).sum()}")
