"""Course Prompt 6.2: the summary tables that answer the 12 sub-questions in documentation/eda_plan.md.

For each sub-question it computes the table(s), saves them in output/tables as CSV files whose
names start with the sub-question number (q01_..., q02_...), and prints them.

Numbers only: no charts and no interpretation. Every mean, median and percentage has the count
of rows behind it. Groups with fewer than 30 rows are flagged. Column headings use the variable
labels from documentation/codebook.md.

Groups (bands) are the ones proposed in the EDA plan:
  age: under 30, 30-39, 40-49, 50-59, 60+
  prior ultras: 0, 1-4, 5-9, 10-24, 25-49, 50+
  average past placement: tenths (0-0.1, 0.1-0.2, ... 0.9-1)
Race country (question 10) is read from the 3-letter code in brackets at the end of the event name;
it is only used for the table and is not saved to the data.
Unusual values (question 11) use the usual rule: more than 1.5 x IQR below the first quartile
or above the third quartile.

Reads the processed data and the codebook; changes no data. Writes only to output/tables.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
CODEBOOK = ROOT / "documentation" / "codebook.md"
OUT = ROOT / "output" / "tables"
OUT.mkdir(parents=True, exist_ok=True)
SMALL = 30                                              # flag groups with fewer rows than this

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_colwidth", 60)

df = pd.read_csv(DATA, low_memory=False)

# ---------------------------------------------------------------- labels from the codebook
LABEL = {}
for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 11 and cells[0] not in ("Name", "---"):
        LABEL[cells[0]] = cells[1].split("Justin's label: ")[-1]   # Justin's own label where the publisher is silent

FIN, TOP, AGE, PRI, AVG = (LABEL[v] for v in ["finish_hours", "top_half", "age", "prior_ultras", "avg_past_pct"])

# ---------------------------------------------------------------- groups used by several questions
df["prior_band"] = pd.cut(df["prior_ultras"], [-0.5, 0.5, 4.5, 9.5, 24.5, 49.5, np.inf],
                          labels=["0", "1-4", "5-9", "10-24", "25-49", "50+"])
df["age_band"] = pd.cut(df["age"], [0, 29.5, 39.5, 49.5, 59.5, np.inf],
                        labels=["under 30", "30-39", "40-49", "50-59", "60+"])
df["avg_tenth"] = pd.cut(df["avg_past_pct"], np.linspace(0, 1, 11), include_lowest=True,
                         labels=[f"{a:.1f}-{a + 0.1:.1f}" for a in np.arange(0, 1, 0.1)])
df["decade"] = (df["year"] // 10 * 10).astype(int).astype(str) + "s"
df["race_country"] = df["event_name"].str.extract(r"\(([A-Z]{3})\)\s*$", expand=False)

PRIOR_BAND = "Prior ultras (group)"
AGE_BAND = "Age (group)"


# ---------------------------------------------------------------- helpers
def flag(n):
    return np.where(n < SMALL, f"FLAG: fewer than {SMALL} rows", "")


def one_variable(s, label, extra=None):
    """Center, spread, shape and unusual values of one variable, with the rows behind each number."""
    x = s.dropna()
    n = len(x)
    q1, med, q3 = x.quantile([0.25, 0.5, 0.75])
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    rows = [("Rows with a value", n, len(s)),
            ("Rows missing", len(s) - n, len(s)),
            ("Share missing (%)", 100 * (len(s) - n) / len(s), len(s)),
            ("Mean", x.mean(), n), ("Standard deviation", x.std(), n),
            ("Minimum", x.min(), n), ("First quartile (25%)", q1, n), ("Median", med, n),
            ("Third quartile (75%)", q3, n), ("Maximum", x.max(), n),
            ("IQR (third minus first quartile)", iqr, n),
            ("Skew (0 = symmetric, positive = long right tail)", x.skew(), n),
            ("Lower fence (first quartile - 1.5 x IQR)", lo, n),
            ("Upper fence (third quartile + 1.5 x IQR)", hi, n),
            ("Unusual values below the lower fence", (x < lo).sum(), n),
            ("Unusual values above the upper fence", (x > hi).sum(), n)]
    rows += extra or []
    return pd.DataFrame(rows, columns=["Statistic", label, "Rows behind it"])


def by_group(data, group, group_label, value, value_label):
    """Median and mean of one variable per group, with the rows behind them and the small-group flag."""
    g = data.groupby(group, observed=True)[value]
    t = pd.DataFrame({group_label: g.size().index.astype(str),
                      "Rows in group": g.size().values,
                      f"Rows with {value_label}": g.count().values,
                      f"Median: {value_label}": g.median().values,
                      f"Mean: {value_label}": g.mean().values})
    t["Small group"] = flag(t[f"Rows with {value_label}"])
    return t


def share_top(data, group, group_label):
    """Share of finishers in the top half per group (rows with a top-half value only)."""
    g = data.dropna(subset=["top_half"]).groupby(group, observed=True)["top_half"]
    t = pd.DataFrame({group_label: g.size().index.astype(str),
                      "Rows (top half known)": g.size().values,
                      "Rows in the top half": g.sum().astype(int).values})
    t[f"Share in the top half (%): {TOP}"] = 100 * t["Rows in the top half"] / t["Rows (top half known)"]
    t["Small group"] = flag(t["Rows (top half known)"])
    return t


def corr_row(data, a, b, what):
    pair = data[[a, b]].dropna()
    return (what, LABEL[a], LABEL[b], pair[a].corr(pair[b]), len(pair))


def save(t, name):
    t = t.round(4)
    t.to_csv(OUT / f"{name}.csv", index=False)
    print(f"\n=== {name}  (saved to output/tables/{name}.csv)")
    print(t.to_string(index=False))


# ---------------------------------------------------------------- Q1: finish time and top half
save(one_variable(df["finish_hours"], FIN), "q01a_finish_hours")
th = df["top_half"].dropna()
save(pd.DataFrame({TOP: ["1 (top half)", "0 (not top half)"],
                   "Rows": [int((th == 1).sum()), int((th == 0).sum())],
                   "Share (%)": [100 * (th == 1).mean(), 100 * (th == 0).mean()],
                   "Rows behind the share": [len(th), len(th)]}), "q01b_top_half")

# ---------------------------------------------------------------- Q2: age
save(one_variable(df["age"], AGE), "q02a_age")
a = df["age_band"].value_counts(sort=False)
save(pd.DataFrame({AGE_BAND: a.index.astype(str), "Rows": a.values,
                   "Share of rows with an age (%)": 100 * a.values / a.sum(),
                   "Rows behind the share": a.sum(), "Small group": flag(a.values)}), "q02b_age_groups")

# ---------------------------------------------------------------- Q3: prior ultras
p = df["prior_ultras"]
save(one_variable(p, PRI, extra=[("Rows with 0 prior ultras", int((p == 0).sum()), len(p)),
                                 ("Share with 0 prior ultras (%)", 100 * (p == 0).mean(), len(p)),
                                 ("99th percentile", p.quantile(0.99), len(p)),
                                 ("99.9th percentile", p.quantile(0.999), len(p))]), "q03a_prior_ultras")
b = df["prior_band"].value_counts(sort=False)
save(pd.DataFrame({PRIOR_BAND: b.index.astype(str), "Rows": b.values,
                   "Share of all rows (%)": 100 * b.values / b.sum(),
                   "Rows behind the share": b.sum(), "Small group": flag(b.values)}), "q03b_prior_ultra_groups")

# ---------------------------------------------------------------- Q4: average past placement
save(one_variable(df["avg_past_pct"], AVG), "q04_avg_past_placement")

# ---------------------------------------------------------------- Q5: average past placement vs finish time
save(pd.DataFrame([corr_row(df, "avg_past_pct", "finish_hours", "Pearson correlation")],
                  columns=["Measure", "Variable 1", "Variable 2", "Value", "Rows behind it"]), "q05a_correlation")
save(by_group(df, "avg_tenth", "Average past placement (tenth)", "finish_hours", FIN), "q05b_finish_by_avg_past_tenth")

# ---------------------------------------------------------------- Q6: prior ultras vs finish time
save(pd.DataFrame([corr_row(df, "prior_ultras", "finish_hours", "Pearson correlation")],
                  columns=["Measure", "Variable 1", "Variable 2", "Value", "Rows behind it"]), "q06a_correlation")
save(by_group(df, "prior_band", PRIOR_BAND, "finish_hours", FIN), "q06b_finish_by_prior_ultras")


# ---------------------------------------------------------------- Q7: age by top half
def age_by_top(data):
    rows = []
    for v, name in [(1, "1 (top half)"), (0, "0 (not top half)")]:
        x = data.loc[data["top_half"] == v, "age"].dropna()
        rows.append({TOP: name, "Rows with an age": len(x), f"Mean: {AGE}": x.mean(),
                     "Standard deviation": x.std(), "First quartile": x.quantile(0.25),
                     f"Median: {AGE}": x.median(), "Third quartile": x.quantile(0.75),
                     "IQR": x.quantile(0.75) - x.quantile(0.25)})
    t = pd.DataFrame(rows)
    t.loc[len(t)] = {TOP: "Difference (top half minus not)",
                     "Rows with an age": t["Rows with an age"].sum(),
                     f"Mean: {AGE}": t.iloc[0][f"Mean: {AGE}"] - t.iloc[1][f"Mean: {AGE}"],
                     f"Median: {AGE}": t.iloc[0][f"Median: {AGE}"] - t.iloc[1][f"Median: {AGE}"]}
    t["Small group"] = flag(t["Rows with an age"])
    return t


save(age_by_top(df), "q07_age_by_top_half")

# ---------------------------------------------------------------- Q8: top half by prior-ultra group
save(share_top(df, "prior_band", PRIOR_BAND), "q08_top_half_by_prior_ultras")


# ---------------------------------------------------------------- Q9: prior ultras vs finish time within age groups
def finish_by_age_and_prior(data):
    g = data.groupby(["age_band", "prior_band"], observed=True)["finish_hours"]
    t = g.agg(["size", "count", "median", "mean"]).reset_index()
    t.columns = [AGE_BAND, PRIOR_BAND, "Rows in group", f"Rows with {FIN}", f"Median: {FIN}", f"Mean: {FIN}"]
    t[[AGE_BAND, PRIOR_BAND]] = t[[AGE_BAND, PRIOR_BAND]].astype(str)
    t["Small group"] = flag(t[f"Rows with {FIN}"])
    return t


save(finish_by_age_and_prior(df), "q09_finish_by_age_and_prior_ultras")

# ---------------------------------------------------------------- Q10: time and place
dec = df.groupby("decade").agg(rows=("finish_hours", "size"), n_fin=("finish_hours", "count"),
                               med_fin=("finish_hours", "median"), n_age=("age", "count"),
                               med_age=("age", "median")).reset_index()
dec.columns = ["Decade", "Rows", f"Rows with {FIN}", f"Median: {FIN}", f"Rows with {AGE}", f"Median: {AGE}"]
dec["Small group"] = flag(dec["Rows"])
save(dec, "q10a_by_decade")
missing_country = df["race_country"].isna().sum()
ctry = by_group(df, "race_country", "Race country (from the event name)", "finish_hours", FIN)
ctry = ctry.sort_values("Rows in group", ascending=False)
ctry["Share of all rows (%)"] = 100 * ctry["Rows in group"] / len(df)
save(ctry, "q10b_by_race_country")
print(f"   Rows whose event name has no 3-letter country code in brackets at the end: {missing_country:,}")

# ---------------------------------------------------------------- Q11: missing and unusual values
rows = []
for var in ["avg_past_pct", "age"]:
    for is_missing, name in [(True, "missing"), (False, "not missing")]:
        part = df[df[var].isna() == is_missing]
        fin, th = part["finish_hours"].dropna(), part["top_half"].dropna()
        rows.append({"Variable": LABEL[var], "Group": name, "Rows": len(part),
                     f"Rows with {FIN}": len(fin), f"Median: {FIN}": fin.median(), f"Mean: {FIN}": fin.mean(),
                     "Rows (top half known)": len(th), "Share in the top half (%)": 100 * th.mean()})
miss = pd.DataFrame(rows)
miss["Small group"] = flag(miss["Rows"])
save(miss, "q11a_missing_vs_not")

# unusual values: outside 1.5 x IQR on any of the four numeric variables of questions 1 to 4
unusual = pd.Series(False, index=df.index)
fence_rows = []
for var in ["finish_hours", "age", "prior_ultras", "avg_past_pct"]:
    x = df[var]
    q1, q3 = x.quantile([0.25, 0.75])
    out = (x < q1 - 1.5 * (q3 - q1)) | (x > q3 + 1.5 * (q3 - q1))
    fence_rows.append({"Variable": LABEL[var], "Lower fence": q1 - 1.5 * (q3 - q1),
                       "Upper fence": q3 + 1.5 * (q3 - q1), "Rows outside": int(out.sum())})
    unusual |= out
fence_rows.append({"Variable": "Any of the four", "Rows outside": int(unusual.sum())})
save(pd.DataFrame(fence_rows), "q11b_unusual_values")
kept = df[~unusual]
print(f"   Rows left after removing unusual values: {len(kept):,} of {len(df):,}")

compare = []
for what, data in [("All rows", df), ("Without unusual values", kept)]:
    r5 = corr_row(data, "avg_past_pct", "finish_hours", "")
    r6 = corr_row(data, "prior_ultras", "finish_hours", "")
    t7 = age_by_top(data)
    t8 = share_top(data, "prior_band", PRIOR_BAND).set_index(PRIOR_BAND)
    compare += [
        {"Rows used": what, "Measure": f"Q5 correlation: {AVG} with {FIN}", "Value": r5[3], "Rows behind it": r5[4]},
        {"Rows used": what, "Measure": f"Q6 correlation: {PRI} with {FIN}", "Value": r6[3], "Rows behind it": r6[4]},
        {"Rows used": what, "Measure": "Q7 mean age, top half minus not (years)",
         "Value": t7.iloc[2][f"Mean: {AGE}"], "Rows behind it": t7.iloc[2]["Rows with an age"]}]
    for band in t8.index:
        compare.append({"Rows used": what, "Measure": f"Q8 share in the top half (%), prior ultras {band}",
                        "Value": t8.loc[band, f"Share in the top half (%): {TOP}"],
                        "Rows behind it": t8.loc[band, "Rows (top half known)"]})
cmp = pd.DataFrame(compare)
cmp["Small group"] = flag(cmp["Rows behind it"])
save(cmp, "q11c_questions_5_to_8_without_unusual")
save(finish_by_age_and_prior(kept), "q11d_question_9_without_unusual")

# ---------------------------------------------------------------- Q12: correlation matrix
VARS = ["finish_hours", "top_half", "age", "prior_ultras", "avg_past_pct"]
corr = df[VARS].corr()                                   # pairwise: each pair uses the rows where both are known
known = df[VARS].notna().astype(int)
counts = known.T @ known                                 # rows behind each pair
corr.index = corr.columns = [LABEL[v] for v in VARS]
counts.index = counts.columns = [LABEL[v] for v in VARS]
save(corr.reset_index().rename(columns={"index": "Pearson correlation"}), "q12a_correlation_matrix")
save(counts.reset_index().rename(columns={"index": "Rows behind each correlation"}), "q12b_correlation_counts")

# ---------------------------------------------------------------- Prompt 6.4: full correlation matrix
# Every numeric variable in the processed file, including the yes/no target top_half (1 = top half)
# and female (1 = F, 0 = M). athlete_id is left out: it is an identifier, not an amount.
# Pearson correlation, pairwise: each pair uses the rows where both values are present.
import textwrap                                         # noqa: E402  (used only for the heat-map labels)

import matplotlib                                       # noqa: E402
matplotlib.use("Agg")                                   # draw to a file, no window
import matplotlib.pyplot as plt                         # noqa: E402

FIG = ROOT / "output" / "figures"
FIG.mkdir(parents=True, exist_ok=True)
ALL = ["finish_hours", "top_half", "race_pct", "age", "birth_year", "female", "prior_ultras", "prior_100s",
       "avg_past_pct", "year", "race_size", "n_finishers_stated", "distance_mi"]
# pairs where one variable is built from the other (so a strong correlation is expected by construction)
BUILT = {frozenset(p) for p in [("top_half", "race_pct"), ("age", "birth_year"), ("age", "year"),
                                ("birth_year", "year"), ("prior_ultras", "prior_100s"),
                                ("race_size", "n_finishers_stated")]}

full = df[ALL].corr()
known_all = df[ALL].notna().astype(int)
full_n = known_all.T @ known_all
complete = len(df[ALL].dropna())
names = [LABEL[v] for v in ALL]

t = full.copy()
t.index, t.columns = names, names
save(t.reset_index().rename(columns={"index": "Pearson correlation"}), "q12c_full_correlation_matrix")
t = full_n.copy()
t.index, t.columns = names, names
save(t.reset_index().rename(columns={"index": "Rows behind each correlation"}), "q12d_full_correlation_counts")
print(f"   Rows used: each pair uses the rows where both values are present, from {int(full_n.values.min()):,} "
      f"to {int(full_n.values.max()):,} rows; {complete:,} rows have all {len(ALL)} values.")

pairs = []
for i, a in enumerate(ALL):
    for b in ALL[i + 1:]:
        r = full.loc[a, b]
        if abs(r) >= 0.2:
            pairs.append({"Variable 1": LABEL[a], "Variable 2": LABEL[b], "Correlation": r,
                          "Size (absolute value)": abs(r), "Rows behind it": int(full_n.loc[a, b]),
                          "One is built from the other": "yes" if frozenset((a, b)) in BUILT else ""})
pairs = pd.DataFrame(pairs).sort_values("Size (absolute value)", ascending=False).drop(columns="Size (absolute value)")
save(pairs, "q12e_pairs_0.2_or_more")

# heat map: value printed in each cell; color scale centered on zero (blue = negative, red = positive)
fig, ax = plt.subplots(figsize=(17, 14))
im = ax.imshow(full.values, cmap="RdBu_r", vmin=-1, vmax=1)
wrapped = [textwrap.fill(n, 30) for n in names]
ax.set_xticks(range(len(ALL)), wrapped, rotation=90, fontsize=8)
ax.set_yticks(range(len(ALL)), wrapped, fontsize=8)
for i in range(len(ALL)):
    for j in range(len(ALL)):
        v = full.values[i, j]
        ax.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=8, color="white" if abs(v) > 0.6 else "black")
fig.colorbar(im, ax=ax, fraction=0.04, label="Pearson correlation (0 = no straight-line relationship)")
ax.set_title(f"Correlations among the numeric variables, 100-mile finishes "
             f"(pairwise; {int(full_n.values.min()):,} to {int(full_n.values.max()):,} rows per pair)", fontsize=11)
fig.tight_layout()
fig.savefig(FIG / "q12_correlation_heatmap.png", dpi=150)
plt.close(fig)
print("   Heat map saved to output/figures/q12_correlation_heatmap.png")

print(f"\nDone: {len(list(OUT.glob('q*.csv')))} tables in output/tables")
