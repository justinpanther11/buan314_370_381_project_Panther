"""
Data for the interactive HTML report (course Prompt 11.1).

Builds, from the processed data, exactly the numbers each view in the page needs
(documentation/interactive_plan.md, plus the three model figures of the static report)
and saves them in one file: output/page_data.json. Nothing here is typed by hand.

- No identifiers of people or races: only group summaries and binned counts.
- Labels and units come from documentation/codebook.md.
- The same rules as scripts/23_figures.py (figures 5-12), 24_explorer_table.py (explorer)
  and 26_models.py (model figures), so every number should match output/tables.
- How the data were summarized and rounded is written into a marked section at the end of
  documentation/wrangling_log.md (replaced on every run, so it never doubles up).

Reads only the processed data and changes nothing in it.
Run:  py scripts/28_page_data.py
"""
import json
import sys
from itertools import product
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
CODEBOOK = ROOT / "documentation" / "codebook.md"
LOG = ROOT / "documentation" / "wrangling_log.md"
TABLES = ROOT / "output" / "tables"
OUT = ROOT / "output" / "page_data.json"
sys.stdout.reconfigure(encoding="utf-8")

# ---------------------------------------------------------------- read the data (only the columns the views use)
COLS = ["finish_hours", "top_half", "age", "prior_ultras", "avg_past_pct", "female"]
df = pd.read_csv(DATA, usecols=COLS)

# ---------------------------------------------------------------- labels and units from the codebook
LABEL, UNIT = {}, {}
for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 11 and cells[0] not in ("Name", "---"):
        LABEL[cells[0]] = cells[1].split("Justin's label: ")[-1].replace(" (numeric target)", "")
        UNIT[cells[0]] = cells[3]

# ---------------------------------------------------------------- the same groups as the figures
AGE_ORDER = ["under 30", "30-39", "40-49", "50-59", "60+"]
PRIOR_ORDER = ["0", "1-4", "5-9", "10-24", "25-49", "50+"]
TENTH_ORDER = [f"{a / 10:.1f}-{(a + 1) / 10:.1f}" for a in range(10)]
df["age_band"] = pd.cut(df["age"], [0, 29.5, 39.5, 49.5, 59.5, np.inf], labels=AGE_ORDER)
df["prior_band"] = pd.cut(df["prior_ultras"], [-0.5, 0.5, 4.5, 9.5, 24.5, 49.5, np.inf], labels=PRIOR_ORDER)
df["avg_tenth"] = pd.cut(df["avg_past_pct"], np.linspace(0, 1, 11), include_lowest=True, labels=TENTH_ORDER)


def r4(x):
    """Round to 4 decimals, the same as the saved tables; empty stays empty (null in the file)."""
    return None if pd.isna(x) else round(float(x), 4)


def view(columns, rows, **extra):
    """One view: column names, then one list of values per row (smaller than repeating the names)."""
    return {"columns": columns, "rows": rows, **extra}


page = {"about": {
    "made_by": "scripts/28_page_data.py",
    "from": "data/processed/hundred_mile_finishes.csv",
    "processed_rows": len(df),
    "source": "The big dataset of ultra-marathon running (Kaggle, aiaiaidavid), 100-mile finishes.",
    "rounding": "4 decimals, except the explorer (2 decimals, as in explorer_summary.csv); counts are whole numbers.",
    "labels": {c: {"label": LABEL[c], "unit": UNIT[c]} for c in COLS},
}}

# ================================================================ Figure 5 (bars, hover)
rows5 = df.dropna(subset=["avg_tenth", "finish_hours"])
g5 = rows5.groupby("avg_tenth", observed=False)["finish_hours"]
page["fig05"] = view(["Average past placement (tenth)", "Rows", "Median finish hours"],
                     [[t, int(g5.count()[t]), r4(g5.median()[t])] for t in TENTH_ORDER])

# ================================================================ Figure 7 (box plots, hover)
rows7 = df.dropna(subset=["age", "top_half"])


def whisker_ends(a):
    q1, q3 = a.quantile(0.25), a.quantile(0.75)
    inside = a[(a >= q1 - 1.5 * (q3 - q1)) & (a <= q3 + 1.5 * (q3 - q1))]
    return inside.min(), inside.max()


out7 = []
for name, d in (("All finishers", rows7), ("Men", rows7[rows7["female"] == 0]),
                ("Women", rows7[rows7["female"] == 1])):
    for code, half in ((1, "Top half"), (0, "Not top half")):
        a = d.loc[d["top_half"] == code, "age"]
        lo, hi = whisker_ends(a)
        out7.append([name, half, len(a), r4(a.mean()), r4(a.quantile(0.25)), r4(a.median()),
                     r4(a.quantile(0.75)), r4(lo), r4(hi)])
page["fig07"] = view(["Group", "Finish", "Rows", "Mean age", "25th percentile", "Median age",
                      "75th percentile", "Lower whisker", "Upper whisker"], out7)

# ================================================================ Figure 8 (bars, static)
rows8 = df.dropna(subset=["top_half"])
g8 = rows8.groupby("prior_band", observed=False)["top_half"]
page["fig08"] = view(["Prior ultras (group)", "Rows (top half known)", "Rows in the top half",
                      "Share in the top half (%)"],
                     [[p, int(g8.size()[p]), int(g8.sum()[p]), r4(100 * g8.mean()[p])] for p in PRIOR_ORDER],
                     all_finishers={"Rows (top half known)": len(rows8),
                                    "Share in the top half (%)": r4(100 * rows8["top_half"].mean())})

# ================================================================ Figure 9 (lines, legend click, hover)
rows9 = df.dropna(subset=["prior_band", "age_band", "finish_hours"])
g9 = rows9.groupby(["age_band", "prior_band"], observed=False)["finish_hours"]
n9, med9 = g9.count(), g9.median()
page["fig09"] = view(["Age group", "Prior ultras", "Rows", "Median finish hours"],
                     [[a, p, int(n9[(a, p)]), r4(med9[(a, p)])] for a in AGE_ORDER for p in PRIOR_ORDER])

# ================================================================ Figure 11 (dots, static)
out11 = []
for col, name in (("avg_past_pct", "Average past placement"), ("age", "Age")):
    for missing in (True, False):
        d = df[df[col].isna() == missing]
        t = d["top_half"].dropna()
        out11.append([name, "missing" if missing else "not missing", int(d["finish_hours"].notna().sum()),
                      r4(d["finish_hours"].median()), len(t), r4(100 * t.mean())])
page["fig11"] = view(["Variable", "Group", "Rows", "Median finish time (h)", "Rows (top half known)",
                      "Share in the top half (%)"], out11,
                     all_finishers={"Median finish time (h)": r4(df["finish_hours"].median()),
                                    "Rows": int(df["finish_hours"].notna().sum()),
                                    "Share in the top half (%)": r4(100 * df["top_half"].dropna().mean()),
                                    "Rows (top half known)": int(df["top_half"].notna().sum())})

# ================================================================ Figure 12 (correlation matrix, static)
VARS12 = ["finish_hours", "top_half", "age", "prior_ultras", "avg_past_pct"]
corr12 = df[VARS12].corr()
known12 = df[VARS12].notna().astype(int)
both12 = known12.T @ known12
page["fig12"] = view(["Variable 1", "Variable 2", "Correlation", "Rows"],
                     [[LABEL[a], LABEL[b], r4(corr12.loc[a, b]), int(both12.loc[a, b])]
                      for i, a in enumerate(VARS12) for b in VARS12[i + 1:]],
                     order=[LABEL[v] for v in VARS12])

# ================================================================ Explorer (two menus, bars and a summary line)
ex = df[df["finish_hours"].notna()].copy()
ex["age_band"] = ex["age_band"].cat.add_categories("Age missing").fillna("Age missing")
ex["avg_tenth"] = ex["avg_tenth"].cat.add_categories("Missing").fillna("Missing")
out_ex = []
for age, prior, tenth in product(["All ages"] + AGE_ORDER + ["Age missing"], ["All"] + PRIOR_ORDER,
                                 ["All"] + TENTH_ORDER + ["Missing"]):
    pick = ex
    if age != "All ages":
        pick = pick[pick["age_band"] == age]
    if prior != "All":
        pick = pick[pick["prior_band"] == prior]
    if tenth != "All":
        pick = pick[pick["avg_tenth"] == tenth]
    known = pick["top_half"].dropna()
    out_ex.append([age, prior, tenth, len(pick),
                   round(float(pick["finish_hours"].median()), 2) if len(pick) else None,
                   len(known), int(known.sum()),
                   round(float(100 * known.mean()), 2) if len(known) else None,
                   len(pick) < 30])
page["explorer"] = view(["Age band", "Prior ultras (group)", "Average past placement (tenth)", "Rows",
                         "Median finish hours", "Rows (top half known)", "Rows in the top half",
                         "Share in the top half (%)", "Small group"], out_ex, small_group_below=30)

# ================================================================ Model figures (same fits as 26_models.py)
P = ["avg_past_pct", "age", "prior_ultras", "female"]


def ols(target):
    used = df.dropna(subset=[target] + P)
    return used, sm.OLS(used[target], sm.add_constant(used[P])).fit()


def hexes(x, y, extent=None):
    """The same 60-wide hexagon grid as the static figure: each hexagon's center and its count."""
    fig, ax = plt.subplots()
    hb = ax.hexbin(x, y, gridsize=60, extent=extent, mincnt=1)
    centers, counts = hb.get_offsets(), hb.get_array()
    shape = hb.get_paths()[0].vertices[:6]          # the six corners, relative to a center
    plt.close(fig)
    return {"columns": ["Center x", "Center y", "Finishes"],
            "rows": [[r4(cx), r4(cy), int(n)] for (cx, cy), n in zip(centers, counts)],
            "hexagon_corners": [[r4(a), r4(b)] for a, b in shape]}


used1, m1 = ols("finish_hours")
pred1, err1 = m1.fittedvalues, used1["finish_hours"] - m1.fittedvalues
fit1 = {"R-squared": r4(m1.rsquared), "RMSE (hours)": r4(np.sqrt(np.mean(err1 ** 2))), "Rows used": len(used1)}
hi = float(np.ceil(max(used1["finish_hours"].max(), pred1.max()) / 10) * 10)
page["model1_predicted_vs_actual"] = {**hexes(pred1, used1["finish_hours"], (0, hi, 0, hi)),
                                      "x": "Predicted finish time (hours)", "y": "Actual finish time (hours)",
                                      "axis_range": [0, hi], "fit": fit1}
page["model1_errors_vs_predicted"] = {**hexes(pred1, err1),
                                      "x": "Predicted finish time (hours)",
                                      "y": "Prediction error (hours), actual minus predicted", "fit": fit1}

used2, m2 = ols("top_half")
p2, actual2 = m2.fittedvalues, used2["top_half"].astype(int)
edges = np.linspace(min(0, p2.min()), max(1, p2.max()), 61)
panels = []
for value, name in ((1, "Actually finished in the top half"), (0, "Actually not in the top half")):
    vals = p2[actual2 == value]
    panels.append({"panel": name, "Rows": len(vals), "Predicted 0.5 or more": int((vals >= 0.5).sum()),
                   "Finishes per bin": [int(c) for c in np.histogram(vals, edges)[0]]})
page["model2_predicted_probability"] = {
    "x": "Predicted probability of finishing in the top half", "bin_edges": [r4(e) for e in edges],
    "panels": panels,
    "fit": {"R-squared": r4(m2.rsquared), "Rows used": len(used2),
            "Share correct at 0.5 (%)": r4(100 * (actual2 == (p2 >= 0.5)).mean()),
            "Below 0": int((p2 < 0).sum()), "Above 1": int((p2 > 1).sum())}}

# ================================================================ Tables 1-6 of the static report (Prompt 11.2)
# Same contents as report/static/tables (scripts/27_report_tables.py), worked out here from the processed data.
# Table 1 copies the codebook's Label, Observed and Missing cells, as scripts/27_report_tables.py does for
# the static report, so the two tables match word for word (audit, Prompt 11.5).
KEY = ["finish_hours", "top_half", "female", "age", "prior_ultras", "avg_past_pct"]
cb_lines = [l for l in CODEBOOK.read_text(encoding="utf-8").splitlines() if l.startswith("| ")]
cb_head = [c.strip() for c in cb_lines[0].strip("|").split("|")]
cb_rows = [[c.strip() for c in l.strip("|").split("|")] for l in cb_lines[1:] if not set(l) <= set("|- ")]
pick = [cb_head.index(k) for k in ("Name", "Label", "Observed (from the file)", "Missing")]
key_rows = [[r[i] for i in pick] for r in cb_rows if r[0] in KEY]
page["table_key_variables"] = view(["Variable", "Meaning", "Observed", "Missing"], key_rows)

NAMES = {"const": "Intercept", "avg_past_pct": "Average past placement (0 = first, 1 = last)",
         "age": "Age (years)", "prior_ultras": "Prior ultras (count)", "female": "Female (1 = female, 0 = male)"}
for key, m in (("table_model1_estimates", m1), ("table_model2_estimates", m2)):
    page[key] = view(["Predictor", "Estimate", "Standard error", "t", "p-value"],
                     [[NAMES[v], r4(m.params[v]), r4(m.bse[v]), round(float(m.tvalues[v]), 2), float(m.pvalues[v])]
                      for v in ["const"] + P],
                     rows_used=int(m.nobs), rows_left_out=len(df) - int(m.nobs))

called2 = (p2 >= 0.5).astype(int)
page["table_model_fit"] = view(["Measure", "Model 1: finish time", "Model 2: top half"], [
    ["R-squared", round(m1.rsquared, 3), round(m2.rsquared, 3)],
    ["Typical prediction error (RMSE)", f"{fit1['RMSE (hours)']:.2f} hours", None],
    ["Rows used", int(m1.nobs), int(m2.nobs)],
    ["Share classified correctly at 0.5", None, f"{100 * (actual2 == called2).mean():.2f}%"],
    ["Always guessing the more common category", None,
     f"{100 * max(actual2.mean(), 1 - actual2.mean()):.2f}%"],
    ["Smallest and largest prediction", None, f"{p2.min():.2f} to {p2.max():.2f}"],
    ["Predictions below 0", None, f"{int((p2 < 0).sum()):,} ({100 * (p2 < 0).mean():.2f}%)"],
    ["Predictions above 1", None, f"{int((p2 > 1).sum()):,} ({100 * (p2 > 1).mean():.2f}%)"]])

page["table_model2_classification"] = view(["", "Predicted: not top half", "Predicted: top half"], [
    ["Actual: not top half", int(((actual2 == 0) & (called2 == 0)).sum()), int(((actual2 == 0) & (called2 == 1)).sum())],
    ["Actual: top half", int(((actual2 == 1) & (called2 == 0)).sum()), int(((actual2 == 1) & (called2 == 1)).sum())]])

# the four cases chosen by Justin, the same values as in scripts/26_models.py
CASES = [("1: a newer ultrarunner", 0.150602, 28, 1, 0), ("2: an experienced runner", 0.30, 40, 15, 1),
         ("3: a veteran", 0.45, 55, 60, 0), ("4: a repeat 100-mile winner", 0.2342, 44, 7, 1)]
lo_hi = {p: (used1[p].min(), used1[p].max()) for p in P}
scen = []
for name, *vals in CASES:
    x = dict(zip(P, vals))
    inside = all(lo_hi[p][0] <= x[p] <= lo_hi[p][1] for p in P)
    pr = lambda m: m.params["const"] + sum(m.params[p] * x[p] for p in P)
    scen.append([name, round(x["avg_past_pct"], 4), x["age"], x["prior_ultras"], "female" if x["female"] else "male",
                 round(pr(m1), 2), round(pr(m2), 2), "no" if inside else "yes"])
page["table_scenarios"] = view(["Case", "Avg past placement", "Age", "Prior ultras", "Gender", "Finish time (h)",
                                "P(top half)", "Beyond the data?"], scen)

# ================================================================ save
JSON_TEXT = json.dumps(page, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
OUT.write_text(JSON_TEXT, encoding="utf-8")
print(f"Saved {OUT.relative_to(ROOT).as_posix()}: {OUT.stat().st_size:,} bytes ({OUT.stat().st_size / 1024:.1f} KB)")
print("\nRecords per view")
for key, v in page.items():
    if key != "about":
        n = len(v["rows"]) if "rows" in v else sum(len(p["Finishes per bin"]) for p in v["panels"])
        print(f"  {key:30s} {n:5d}")

# ================================================================ Verify: one number per view against output/tables
t = lambda name: pd.read_csv(TABLES / name)
checks = [
    ("fig05", "rows in tenth 0.0-0.1", page["fig05"]["rows"][0][1], t("fig05_summary.csv")["Rows"][0]),
    ("fig07", "mean age, all finishers, top half", page["fig07"]["rows"][0][3], t("fig07_summary.csv")["Mean age"][0]),
    ("fig08", "share in top half, 50+ (%)", page["fig08"]["rows"][-1][3],
     t("fig08_summary.csv")["Share in the top half (%)"].iloc[-1]),
    ("fig09", "total rows", sum(r[2] for r in page["fig09"]["rows"]), t("fig09_summary.csv")["Rows"].sum()),
    ("fig11", "median hours, avg past placement missing", page["fig11"]["rows"][0][3],
     t("fig11_summary.csv")["Median finish time (h)"][0]),
    ("fig12", "finish time with avg past placement", page["fig12"]["rows"][3][2],
     t("fig12_summary.csv")["Correlation"][3]),
    ("explorer", "rows in the top half, all/all/all", page["explorer"]["rows"][0][6],
     t("explorer_summary.csv")["Rows in the top half"][0]),
    ("model1 (both)", "hexagon counts added up", sum(r[2] for r in page["model1_predicted_vs_actual"]["rows"]),
     t("model1_fit.csv")["Rows used"][0]),
    ("model1 (both)", "R-squared", fit1["R-squared"], round(t("model1_fit.csv")["R-squared"][0], 4)),
    ("model2", "bin counts added up", sum(sum(p["Finishes per bin"]) for p in panels), t("model2_fit.csv")["Rows used"][0]),
    ("model2", "share correct at 0.5 (%)", page["model2_predicted_probability"]["fit"]["Share correct at 0.5 (%)"],
     round(t("model2_fit.csv")["Share correct at 0.5 (%)"][0], 4)),
    ("table 2", "Model 1 estimate, average past placement", page["table_model1_estimates"]["rows"][1][1],
     round(t("model1_finish_time_estimates.csv")["Estimate"][1], 4)),
    ("table 5", "actual and predicted top half", page["table_model2_classification"]["rows"][1][2],
     t("model2_confusion_table.csv").iloc[1, 2]),
    ("table 6", "case 1 finish time (h)", page["table_scenarios"]["rows"][0][5],
     round(t("scenario_predictions.csv").iloc[0, 5], 2)),
]
print("\nVerify: page data file against output/tables")
print(f"  {'View':15s} {'Number':42s} {'Page data':>12s} {'output/tables':>14s}  Same?")
for v, what, a, b in checks:
    print(f"  {v:15s} {what:42s} {a:>12} {b:>14}  {'yes' if abs(float(a) - float(b)) < 1e-4 else 'NO'}")

# ================================================================ wrangling log: how the page data were summarized
MARK = "<!-- page data (scripts/28_page_data.py) -->"
section = f"""{MARK}
## Page data for the interactive report

Written by scripts/28_page_data.py (course Prompt 11.1); rerun the script instead of editing. Nothing is removed from or changed in the processed file; these are summaries saved in output/page_data.json for the HTML report. No sampling. No identifiers of people or races.

| View | How the data were summarized | Rounding | Rows used | Records in the file |
|---|---|---|---|---|
| Figure 5 | Rows and median finish hours per tenth of average past placement | 4 decimals | {len(rows5):,} | 10 |
| Figure 7 | Rows, mean, quartiles, median and whisker ends (1.5 × IQR) of age, by group and top half | 4 decimals | {len(rows7):,} | 6 |
| Figure 8 | Rows, rows in the top half and share, per prior-ultras group | 4 decimals | {len(rows8):,} | 6 |
| Figure 9 | Rows and median finish hours per age group × prior-ultras group | 4 decimals | {len(rows9):,} | 30 |
| Figure 11 | Rows, median finish time and top-half share, missing vs not missing | 4 decimals | {int(df['finish_hours'].notna().sum()):,} | 4 |
| Figure 12 | Correlation and rows for each of 10 pairs (each pair uses rows where both values are known) | 4 decimals | up to {int(both12.values.max()):,} | 10 |
| Explorer | Rows, median finish hours, rows in the top half and share for every age band × prior-ultras group × tenth, each with an All choice; groups under 30 runners marked small | 2 decimals | {len(ex):,} | {len(out_ex)} |
| Model 1 figures (2) | Finishes counted in a 60-wide hexagon grid (the same grid as the static figures), hexagon centers kept | 4 decimals | {len(used1):,} | {len(page['model1_predicted_vs_actual']['rows'])} + {len(page['model1_errors_vs_predicted']['rows'])} |
| Model 2 figure | Finishes counted in 60 bins of predicted probability, one panel per actual outcome | 4 decimals (bin edges) | {len(used2):,} | 120 |
| Tables 1-6 | Key variables (range, median, counts, missing); both models' estimates; fit; predicted against actual at 0.5; the four cases | 4 decimals for estimates; as printed in the static report for the rest | {len(df):,} / {len(used1):,} | 6 + 5 + 5 + 8 + 2 + 4 |
"""
text = LOG.read_text(encoding="utf-8")
text = text.split(MARK)[0].rstrip() + "\n\n" + section
LOG.write_text(text, encoding="utf-8")
print("\nUpdated the page-data section of documentation/wrangling_log.md")

# ================================================================ write the same data into the page (Prompt 11.2)
# docs/index.html holds the data between two marker lines; everything between them is replaced.
HTML = ROOT / "docs" / "index.html"
START, END = "<!-- PAGE DATA START", "<!-- PAGE DATA END -->"
if HTML.exists():
    html = HTML.read_bytes().decode("utf-8")
    a = html.index("-->", html.index(START)) + 3       # just after the start marker line
    b = html.index(END)
    block = ('\n<script id="page-data" type="application/json">'
             + JSON_TEXT.replace("</", "<\\/") + "</script>\n")   # "</" escaped so the block cannot end early
    HTML.write_bytes((html[:a] + block + html[b:]).encode("utf-8"))
    print(f"Wrote the data into docs/index.html: page now {HTML.stat().st_size:,} bytes")
else:
    print("docs/index.html not found; data not written into the page")
