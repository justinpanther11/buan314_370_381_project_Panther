"""
Evidence for candidate predictors (course Prompt 8.1). Fits nothing.
For each numeric candidate: its correlation with each target and the rows behind it.
For each categorical candidate: the mean finish time and the share in the top half per group,
with the rows behind each, and the gap from the largest group.

Reads only the processed data and changes nothing in it.
Run:  py scripts/25_predictor_candidates.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
TABLES = ROOT / "output" / "tables"
pd.set_option("display.width", 200)

df = pd.read_csv(DATA, low_memory=False)
# race country: the 3-letter code in brackets at the end of the event name (same rule as scripts/18_explore.py)
df["race_country"] = df["event_name"].str.extract(r"\(([A-Z]{3})\)\s*$", expand=False)

# ---------------------------------------------------------------- numeric candidates
NUMERIC = ["age", "prior_ultras", "prior_100s", "avg_past_pct", "year", "distance_mi",
           "birth_year", "race_size", "n_finishers_stated", "race_pct"]
rows = []
for c in NUMERIC:
    out = {"Candidate": c}
    for t in ("finish_hours", "top_half"):
        pair = df[[c, t]].dropna()
        out[f"r with {t}"] = round(pair[c].corr(pair[t]), 4)
        out[f"rows ({t})"] = len(pair)
    rows.append(out)
numeric = pd.DataFrame(rows)
print("Numeric candidates: correlation with each target (rows where both are known)")
print(numeric.to_string(index=False))
numeric.to_csv(TABLES / "p8_1a_numeric_candidates.csv", index=False)

# pairs of numeric candidates correlated above 0.8 (either sign)
cands = NUMERIC[:-1]                       # race_pct left out: it is a version of the target
corr = df[cands].corr()
high = [(a, b, round(corr.loc[a, b], 4), len(df[[a, b]].dropna()))
        for i, a in enumerate(cands) for b in cands[i + 1:] if abs(corr.loc[a, b]) > 0.8]
print("\nCandidate pairs correlated above 0.8:", high if high else "none")

# ---------------------------------------------------------------- categorical candidates
# The 8 groups with the most rows are shown; the rest are summed into "Other" for this table only.
def by_group(col, keep=8):
    g = df[col].fillna("Missing")
    top = g.value_counts().index[:keep]
    g = g.where(g.isin(top), "Other")
    t = df.assign(group=g).groupby("group").agg(
        **{"Rows": ("finish_hours", "size"),
           "Rows with finish time": ("finish_hours", "count"),
           "Mean finish hours": ("finish_hours", "mean"),
           "Median finish hours": ("finish_hours", "median"),
           "Rows with top half": ("top_half", "count"),
           "Share in the top half (%)": ("top_half", lambda s: 100 * s.mean())})
    t = t.sort_values("Rows", ascending=False)
    ref = t.index[0]
    t["Compared with"] = ref                     # the largest group
    t["Mean finish gap (h)"] = t["Mean finish hours"] - t.loc[ref, "Mean finish hours"]
    t["Top-half gap (points)"] = t["Share in the top half (%)"] - t.loc[ref, "Share in the top half (%)"]
    t.insert(0, "Candidate", col)
    return t.round(2)


cat = pd.concat([by_group("gender"), by_group("race_country"), by_group("country")])
cat.index.name = "Group"
print("\nCategorical candidates: finish time and top-half share by group")
print(cat.to_string())
cat.to_csv(TABLES / "p8_1b_categorical_candidates.csv")
print("\nSaved output/tables/p8_1a_numeric_candidates.csv and p8_1b_categorical_candidates.csv")
