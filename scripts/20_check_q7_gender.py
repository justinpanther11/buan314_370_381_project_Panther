"""Course Prompt 6.3, check 2 for sub-question 7: does the age gap between top-half and other
finishers hold for men and for women separately?

If gender were behind the -3.1-year gap in table q07, the gap would shrink or vanish within each
gender. Also shows each gender's mean age and top-half share, the two things gender would have
to differ on to create the gap.

Numbers only. Reads the processed data; changes no data. Saves two tables to output/tables.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "output" / "tables"
SMALL = 30

df = pd.read_csv(DATA, usecols=["top_half", "age", "gender"]).dropna(subset=["top_half", "age"])
pd.set_option("display.width", 250)

# Table 1: each gender's mean age and top-half share
rows = []
for name, part in [("All finishers", df), ("M", df[df["gender"] == "M"]), ("F", df[df["gender"] == "F"])]:
    rows.append({"Gender": name, "Rows": len(part), "Mean age": part["age"].mean(),
                 "Median age": part["age"].median(), "Rows in the top half": int(part["top_half"].sum()),
                 "Share in the top half (%)": 100 * part["top_half"].mean()})
t1 = pd.DataFrame(rows).round(2)

# Table 2: the Q7 age gap within each gender
rows = []
for name, part in [("All finishers", df), ("M", df[df["gender"] == "M"]), ("F", df[df["gender"] == "F"])]:
    top = part.loc[part["top_half"] == 1, "age"]
    rest = part.loc[part["top_half"] == 0, "age"]
    rows.append({"Gender": name,
                 "Rows, top half": len(top), "Mean age, top half": top.mean(), "Median age, top half": top.median(),
                 "Rows, not top half": len(rest), "Mean age, not top half": rest.mean(),
                 "Median age, not top half": rest.median(),
                 "Gap in mean age (top minus not)": top.mean() - rest.mean(),
                 "Gap in median age (top minus not)": top.median() - rest.median(),
                 "Small group": "FLAG: fewer than 30 rows" if min(len(top), len(rest)) < SMALL else ""})
t2 = pd.DataFrame(rows).round(2)

for t, name in [(t1, "q07_check2a_age_and_top_half_by_gender"), (t2, "q07_check2b_age_gap_by_gender")]:
    t.to_csv(OUT / f"{name}.csv", index=False)
    print(f"\n=== {name}  (saved to output/tables/{name}.csv)")
    print(t.to_string(index=False))
