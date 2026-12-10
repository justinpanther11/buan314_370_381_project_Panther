"""Course Prompt 6.4, Verify: compare the correlation matrix after cleaning with the one from the
Prompt 2.3 screen (before cleaning), and list every correlation that changed by more than 0.05.

"Before" rebuilds the last Prompt 2.3 screen (scripts/06_screen_candidate_targets.py) in memory
from the raw file, the same way: 100-mile rows (99-101 mi), race = event name + dates, every
timed result ranked, experience from earlier calendar years. Script 06 printed only each driver
against each target; here every pair among the same 10 variables is computed.
"After" is the processed file (the same pairs as table q12c).

Read only: changes no data. Saves one table to output/tables.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "output" / "tables" / "q12f_change_since_screen.csv"
KM_TO_MILES = 0.621371
pd.set_option("display.width", 250)

# ---------------------------------------------------------------- before: the Prompt 2.3 screen (script 06 rules)
print("Loading the raw file... (this may take a minute)")
raw = pd.read_csv(RAW, low_memory=False)
t = (raw["Athlete performance"].str.strip()
     .str.extract(r"^(?:(\d+)d\s*)?(\d+):(\d{2}):(\d{2})\s*h$").astype(float))
secs = t[0].fillna(0) * 86400 + t[1] * 3600 + t[2] * 60 + t[3]
d = raw["Event distance/length"].str.strip().str.extract(r"^(\d+(?:\.\d+)?)\s*(km|mi)$")
miles = d[0].astype(float).where(d[1] == "mi", d[0].astype(float) * KM_TO_MILES)
is_100 = (miles >= 99) & (miles <= 101)
race_pct = secs.groupby(raw["Event name"] + " | " + raw["Event dates"]).rank(pct=True)
keys = [raw["Athlete ID"], raw["Year of event"]]
row_keys = pd.MultiIndex.from_arrays(keys)


def earlier_years(per_year):
    prior = per_year.groupby(level=0).cumsum() - per_year
    return pd.Series(prior.reindex(row_keys).to_numpy(), index=raw.index, dtype=float)


pct_sum = earlier_years(race_pct.fillna(0).groupby(keys).sum())
pct_n = earlier_years(race_pct.notna().groupby(keys).sum())
before = pd.DataFrame({
    "finish_hours": secs / 3600,
    "top_half": (race_pct <= 0.5).astype(float).where(secs.notna()),
    "race_pct": race_pct,
    "age": raw["Year of event"] - raw["Athlete year of birth"],
    "female": raw["Athlete gender"].map({"F": 1, "M": 0}).astype(float),
    "prior_ultras": earlier_years(raw.groupby(keys).size()),
    "prior_100s": earlier_years(is_100.groupby(keys).sum()),
    "avg_past_pct": (pct_sum / pct_n).where(pct_n > 0),
    "year": raw["Year of event"],
    "n_finishers_stated": raw["Event number of finishers"],
})[is_100]
VARS = list(before.columns)

# ---------------------------------------------------------------- after: the processed file
after = pd.read_csv(DATA, usecols=VARS)


def pairs(frame):
    c = frame.corr()
    k = frame.notna().astype(int)
    n = k.T @ k
    return c, n


cb, nb = pairs(before)
ca, na = pairs(after)
rows = []
for i, a in enumerate(VARS):
    for b in VARS[i + 1:]:
        rows.append({"Variable 1": a, "Variable 2": b,
                     "Before (Prompt 2.3 screen)": cb.loc[a, b], "Rows before": int(nb.loc[a, b]),
                     "After cleaning": ca.loc[a, b], "Rows after": int(na.loc[a, b]),
                     "Change (after minus before)": ca.loc[a, b] - cb.loc[a, b]})
cmp = pd.DataFrame(rows)
cmp["Changed by more than 0.05"] = cmp["Change (after minus before)"].abs().gt(0.05).map({True: "YES", False: ""})
cmp = cmp.sort_values("Change (after minus before)", key=abs, ascending=False).round(4)
cmp.to_csv(OUT, index=False)

print(f"\nRows: before {len(before):,} (100-mile rows in the raw file); after {len(after):,} (processed file)")
print(f"Pairs compared: {len(cmp)}; changed by more than 0.05: {(cmp['Changed by more than 0.05'] == 'YES').sum()}\n")
print(cmp.to_string(index=False))
print(f"\nSaved to {OUT.relative_to(ROOT)}")
