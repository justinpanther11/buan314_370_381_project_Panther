"""Course Prompt 6.3, check 1 for sub-question 7: does the age gap between top-half and other
finishers hold within each prior-ultras group?

If experience (prior ultras) were behind the -3.1-year gap in table q07, the gap would shrink or
vanish inside the groups. If it stays about the same in every group, experience is not behind it.

Numbers only. Reads the processed data; changes no data. Saves one table to output/tables.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "output" / "tables" / "q07_check1_age_gap_by_prior_ultras.csv"
SMALL = 30

df = pd.read_csv(DATA, usecols=["top_half", "age", "prior_ultras"]).dropna(subset=["top_half", "age"])
df["group"] = pd.cut(df["prior_ultras"], [-0.5, 0.5, 4.5, 9.5, 24.5, 49.5, np.inf],
                     labels=["0", "1-4", "5-9", "10-24", "25-49", "50+"]).astype(str)

rows = []
for name, part in [("All finishers", df)] + [(g, df[df["group"] == g]) for g in ["0", "1-4", "5-9", "10-24", "25-49", "50+"]]:
    top = part.loc[part["top_half"] == 1, "age"]
    rest = part.loc[part["top_half"] == 0, "age"]
    rows.append({"Prior ultras (group)": name,
                 "Rows, top half": len(top), "Mean age, top half": top.mean(), "Median age, top half": top.median(),
                 "Rows, not top half": len(rest), "Mean age, not top half": rest.mean(),
                 "Median age, not top half": rest.median(),
                 "Gap in mean age (top minus not)": top.mean() - rest.mean(),
                 "Gap in median age (top minus not)": top.median() - rest.median(),
                 "Small group": "FLAG: fewer than 30 rows" if min(len(top), len(rest)) < SMALL else ""})

t = pd.DataFrame(rows).round(2)
t.to_csv(OUT, index=False)
pd.set_option("display.width", 250)
print(t.to_string(index=False))
print(f"\nSaved to {OUT.relative_to(ROOT)}")
