"""
Predictive models (course Part 8). Ordinary linear regression only, fitted on all rows
of the processed data that have every value the model needs; no split, no automatic
choice of variables.

Model 1 (Prompt 8.2): finish time in hours on average past placement, age, prior ultras
and gender. Model 2 (Prompt 8.3): top half (1 = yes, 0 = no) on the same predictors, a
linear probability model. Predictors chosen by Justin (documentation/predictor_reasons.md).

Reads only the processed data and changes nothing in it.
Run:  py scripts/26_models.py
"""
import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from matplotlib.colors import LinearSegmentedColormap

from project_style import use_style, INK, INK_SOFT, SHARE, SHARE_DARK

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
CODEBOOK = ROOT / "documentation" / "codebook.md"
FIGS = ROOT / "output" / "figures"
TABLES = ROOT / "output" / "tables"
SOURCE = ("Source: The big dataset of ultra-marathon running (Kaggle, aiaiaidavid), "
          "100-mile finishes, processed file hundred_mile_finishes.csv.")
SEED = 314                                   # for picking the three check rows
pd.set_option("display.width", 200)
sys.stdout.reconfigure(encoding="utf-8")   # so × and − print correctly in the terminal
use_style()

df = pd.read_csv(DATA, low_memory=False)

# labels from the codebook (same reading as scripts/23_figures.py)
LABEL = {}
for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 11 and cells[0] not in ("Name", "---"):
        LABEL[cells[0]] = cells[1].split("Justin's label: ")[-1].replace(" (numeric target)", "")

# a light-to-ink ramp for the density of points (gray alone means "missing" in this project)
DENSITY = LinearSegmentedColormap.from_list("density", ["#e9edf3", INK])


def caption(ax, text):
    ax.annotate(textwrap.fill(f"{text} {SOURCE}", 105), xy=(-0.12, 0),
                xycoords=("axes fraction", ax.xaxis.label), xytext=(0, -10),
                textcoords="offset points", ha="left", va="top", fontsize=8.5, color=INK_SOFT)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(FIGS / f"{name}.{ext}")
    plt.close(fig)
    print(f"Saved output/figures/{name}.png and .pdf")


def missing_report(target, predictors):
    """Rows left out, and which variable caused it (a row can be missing more than one)."""
    cols = [target] + predictors
    print(f"All rows: {len(df):,}")
    for c in cols:
        print(f"  missing {c}: {df[c].isna().sum():,}")
    print(f"  missing more than one of these: {(df[cols].isna().sum(axis=1) > 1).sum():,}")
    used = df.dropna(subset=cols)
    print(f"Rows left out: {len(df) - len(used):,}; rows used: {len(used):,}")
    return used


def fit(target, predictors, name):
    """Fit, print and save the estimates; return the data used and the fitted model."""
    used = missing_report(target, predictors)
    X = sm.add_constant(used[predictors])
    model = sm.OLS(used[target], X).fit()
    est = pd.DataFrame({"Variable": ["(intercept)"] + predictors,
                        "Label": ["(intercept)"] + [LABEL[p] for p in predictors],
                        "Estimate": model.params.values,
                        "Standard error": model.bse.values,
                        "t": model.tvalues.values,
                        "p-value": model.pvalues.values})
    print("\nEstimates")
    print(est.round(6).to_string(index=False))
    est.to_csv(TABLES / f"{name}_estimates.csv", index=False)
    print(f"Saved output/tables/{name}_estimates.csv")
    return used, model


def equation(target, predictors, model, unit=""):
    b = model.params
    terms = [f"{b['const']:.4f}"]
    for p in predictors:
        sign = "−" if b[p] < 0 else "+"
        terms.append(f"{sign} {abs(b[p]):.4f} × [{LABEL[p]}]")
    text = f"Predicted [{LABEL[target]}]{unit} =\n    " + "\n    ".join(terms)
    print("\nFitted equation\n" + text)
    return text


def check_rows(target, predictors, used, model, unit):
    """Three rows chosen at random (fixed seed): the prediction worked out by hand."""
    b = model.params
    rows = used.sample(3, random_state=SEED)
    print("\nThree check rows (picked with seed 314)")
    for idx, r in rows.iterrows():
        print(f"\nRow {idx} (athlete_id {r['athlete_id']}, race_id {r['race_id']})")
        total, steps = b["const"], [f"{b['const']:.4f}"]
        for p in predictors:
            part = b[p] * r[p]
            total += part
            steps.append(f"({b[p]:.4f} × {r[p]:g} = {part:.4f})")
            print(f"  {p} = {r[p]:g}")
        print("  prediction = " + " + ".join(steps) + f" = {total:.4f}{unit}")
        print(f"  from the model: {model.fittedvalues[idx]:.4f}{unit}; actual: {r[target]:.4f}{unit}; "
              f"error (actual minus predicted): {r[target] - total:.4f}{unit}")


# ================================================================ Model 1 (Prompt 8.2)
# Target: finish time in hours. Predictors: average past placement, age, prior ultras,
# gender (female: 1 = female, 0 = male, so men are the group women are compared with).
print("=" * 70 + "\nModel 1: finish time in hours\n" + "=" * 70)
T1 = "finish_hours"
P1 = ["avg_past_pct", "age", "prior_ultras", "female"]
used1, m1 = fit(T1, P1, "model1_finish_time")
eq1 = equation(T1, P1, m1, " (hours)")
pred1 = m1.fittedvalues
err1 = used1[T1] - pred1
rmse1 = float(np.sqrt(np.mean(err1 ** 2)))
print(f"\nR-squared: {m1.rsquared:.4f}")
print(f"Root mean squared error: {rmse1:.2f} hours")
print(f"Rows used: {len(used1):,}")
print("Categorical predictor: female (1 = female, 0 = male); women are compared with men.")
pd.DataFrame([{"Model": "Model 1: finish time in hours", "R-squared": m1.rsquared,
               "RMSE (hours)": rmse1, "Rows used": len(used1), "Rows left out": len(df) - len(used1)}]
             ).round(4).to_csv(TABLES / "model1_fit.csv", index=False)
print("Saved output/tables/model1_fit.csv")
check_rows(T1, P1, used1, m1, " h")

# figure 1: predicted against actual, with the 45-degree line (where predicted = actual)
fit_note = f"R² = {m1.rsquared:.3f}, RMSE = {rmse1:.2f} h, n = {len(used1):,}"
fig, ax = plt.subplots(figsize=(6.5, 5.6))
lo, hi = 0, float(np.ceil(max(used1[T1].max(), pred1.max()) / 10) * 10)
hb = ax.hexbin(pred1, used1[T1], gridsize=60, extent=(lo, hi, lo, hi), bins="log", mincnt=1,
               cmap=DENSITY, linewidths=0)
ax.plot([lo, hi], [lo, hi], color="#d74040", lw=1.5, ls=(0, (5, 3)), label="Predicted = actual")
ax.set_xlim(lo, hi); ax.set_ylim(lo, hi); ax.set_aspect("equal")
ax.set_xlabel("Predicted finish time (hours)")
ax.set_ylabel("Actual finish time (hours)")
ax.legend(loc="upper left", fontsize=9.5)
bar = fig.colorbar(hb, ax=ax, fraction=0.04, pad=0.02)
bar.set_label("Finishes in each hexagon (log scale)", fontsize=9)
ax.set_title(textwrap.fill(f"Model 1: predicted against actual finish time ({fit_note})", 72),
             fontsize=12, fontweight="normal", loc="left")
caption(ax, f"Each hexagon counts the finishes with that predicted and actual time; darker = more. "
            f"Dashed line: where the prediction equals the actual time. Rows shown: {len(used1):,} "
            f"finishes with every model value known.")
save(fig, "model1_predicted_vs_actual")

# figure 2: prediction errors against predicted values
fig, ax = plt.subplots(figsize=(6.5, 4.8))
ylim = float(np.ceil(np.abs(err1).max() / 10) * 10)
hb = ax.hexbin(pred1, err1, gridsize=60, bins="log", mincnt=1, cmap=DENSITY, linewidths=0)
ax.axhline(0, color="#d74040", lw=1.5, ls=(0, (5, 3)), label="Error = 0")
ax.set_xlabel("Predicted finish time (hours)")
ax.set_ylabel("Prediction error (hours)\nactual minus predicted")
ax.legend(loc="upper left", fontsize=9.5)
bar = fig.colorbar(hb, ax=ax, fraction=0.04, pad=0.02)
bar.set_label("Finishes in each hexagon (log scale)", fontsize=9)
ax.set_title(textwrap.fill(f"Model 1: prediction error against predicted finish time ({fit_note})", 72),
             fontsize=12, fontweight="normal", loc="left")
caption(ax, f"Each hexagon counts the finishes with that predicted time and error; darker = more. "
            f"Above 0 = slower than predicted, below 0 = faster. Rows shown: {len(used1):,} finishes "
            f"with every model value known.")
save(fig, "model1_errors_vs_predicted")


# ================================================================ Model 2 (Prompt 8.3)
# Target: top_half, already in the processed data (cleaning step 25) and in the codebook:
# 1 if race_pct is 0.5 or less (finished in the top half of the race), else 0.
# Nothing is created here; the next lines only check that the coding holds.
print("\n" + "=" * 70 + "\nModel 2: top half (linear probability model)\n" + "=" * 70)
T2 = "top_half"
P2 = ["avg_past_pct", "age", "prior_ultras", "female"]
known = df.dropna(subset=["top_half", "race_pct"])
coding_ok = set(known["top_half"].unique()) <= {0, 1} and \
    bool(((known["race_pct"] <= 0.5).astype(int) == known["top_half"]).all())
print(f"Coding check (top_half is 0 or 1, and 1 exactly when race_pct <= 0.5): "
      f"{'holds' if coding_ok else 'DOES NOT HOLD'} for {len(known):,} rows")

used2, m2 = fit(T2, P2, "model2_top_half")
eq2 = equation(T2, P2, m2, " (probability, 0 to 1)")
p2 = m2.fittedvalues                                   # not trimmed, rounded or capped
below, above = int((p2 < 0).sum()), int((p2 > 1).sum())
print(f"\nR-squared: {m2.rsquared:.4f}")
print(f"Rows used: {len(used2):,}")
print("Categorical predictor: female (1 = female, 0 = male); women are compared with men.")
print(f"Smallest predicted probability: {p2.min():.4f}; largest: {p2.max():.4f}")
print(f"Predictions below 0: {below:,} ({100 * below / len(p2):.2f}%); "
      f"above 1: {above:,} ({100 * above / len(p2):.2f}%)")

# two-by-two table at the 0.5 cutoff
actual = used2[T2].astype(int)
called = (p2 >= 0.5).astype(int)
table2 = pd.crosstab(actual, called).reindex(index=[0, 1], columns=[0, 1], fill_value=0)
table2.index = ["Actual: not top half (0)", "Actual: top half (1)"]
table2.columns = ["Predicted: not top half (< 0.5)", "Predicted: top half (>= 0.5)"]
correct = (actual == called).mean()
share_yes = actual.mean()
baseline = max(share_yes, 1 - share_yes)
common = "top half (1)" if share_yes >= 0.5 else "not top half (0)"
print("\nPredicted against actual (cutoff 0.5)")
print(table2.to_string())
print(f"Share classified correctly: {100 * correct:.2f}% ({int((actual == called).sum()):,} of {len(actual):,})")
print(f"Always guessing the more common category, {common}: {100 * baseline:.2f}%")
table2.to_csv(TABLES / "model2_confusion_table.csv")

# Verify: in a linear regression with an intercept the two numbers are equal
print(f"\nShare of yes rows: {share_yes:.6f}; average predicted probability: {p2.mean():.6f}")

pd.DataFrame([{"Model": "Model 2: top half (linear probability model)", "R-squared": m2.rsquared,
               "Rows used": len(used2), "Rows left out": len(df) - len(used2),
               "Smallest prediction": p2.min(), "Largest prediction": p2.max(),
               "Below 0": below, "Above 1": above,
               "Share correct at 0.5 (%)": 100 * correct,
               "Always guessing the more common category (%)": 100 * baseline,
               "Share of yes rows": share_yes, "Average predicted probability": p2.mean()}]
             ).round(6).to_csv(TABLES / "model2_fit.csv", index=False)
print("Saved output/tables/model2_confusion_table.csv and model2_fit.csv")

# figure: predicted probability, actual top-half rows and actual other rows in two panels
bins = np.linspace(min(0, p2.min()), max(1, p2.max()), 61)
fig, axes = plt.subplots(2, 1, figsize=(6.5, 5.8), sharex=True)
for ax, value, name, color in ((axes[0], 1, "Actually finished in the top half", SHARE_DARK),
                               (axes[1], 0, "Actually not in the top half", SHARE)):
    vals = p2[actual == value]
    ax.hist(vals, bins=bins, color=color, edgecolor="white", linewidth=0.4)
    ax.axvline(0.5, color=INK, lw=1.2, ls=(0, (5, 3)))
    for edge in (0, 1):
        ax.axvline(edge, color=INK_SOFT, lw=0.8)
    yes_here = int((vals >= 0.5).sum())
    ax.set_title(f"{name} (n = {len(vals):,}; {yes_here:,} predicted 0.5 or more)",
                 fontsize=10, fontweight="bold", loc="left")
    ax.set_ylabel("Finishes")
    ax.grid(axis="x", visible=False)
axes[0].text(0.5, axes[0].get_ylim()[1] * 0.95, " cutoff 0.5", fontsize=9, va="top", color=INK)
axes[1].set_xlabel("Predicted probability of finishing in the top half (lines at 0 and 1)")
fig.suptitle(textwrap.fill(f"Model 2: predicted probability of the top half, by what actually happened "
                           f"(R² = {m2.rsquared:.3f}, {100 * correct:.2f}% correct at 0.5, "
                           f"n = {len(used2):,})", 72),
             fontsize=12, x=0.02, ha="left", y=1.0)
caption(axes[1], f"Bars count finishes by predicted probability (same bins in both panels). Dashed line: "
                 f"the 0.5 cutoff. Predictions are not capped: {below:,} are below 0 and {above:,} above 1. "
                 f"Rows shown: {len(used2):,} finishes with every model value known.")
save(fig, "model2_predicted_probability")


# ================================================================ Scenario predictions (Prompt 8.4)
# Four cases chosen by Justin. Each has a value for every predictor; both models use the same four.
print("\n" + "=" * 70 + "\nScenario predictions\n" + "=" * 70)
CASES = pd.DataFrame([
    {"Case": "1: a newer ultrarunner", "avg_past_pct": 0.150602, "age": 28, "prior_ultras": 1, "female": 0},
    {"Case": "2: an experienced runner", "avg_past_pct": 0.30, "age": 40, "prior_ultras": 15, "female": 1},
    {"Case": "3: a veteran", "avg_past_pct": 0.45, "age": 55, "prior_ultras": 60, "female": 0},
    # case 4: a real runner's results gathered by Justin from public race pages (no name kept);
    # average of place / finishers over 7 ultras, one field size imputed as 5 finishers
    {"Case": "4: a repeat 100-mile winner", "avg_past_pct": 0.2342, "age": 44, "prior_ultras": 7, "female": 1},
])
# the range seen in the rows each model used (both models used the same 169,262 rows)
ranges = {p: (used1[p].min(), used1[p].max()) for p in P1}
print("Range of each predictor in the rows used: "
      + "; ".join(f"{p} {lo:g} to {hi:g}" for p, (lo, hi) in ranges.items()))


def predict(model, row, predictors):
    b = model.params
    return b["const"] + sum(b[p] * row[p] for p in predictors)


out = []
for _, c in CASES.iterrows():
    outside = [f"{p} = {c[p]:g} (data {ranges[p][0]:g} to {ranges[p][1]:g})"
               for p in P1 if not ranges[p][0] <= c[p] <= ranges[p][1]]
    out.append({**c.to_dict(),
                "Model 1: predicted finish time (hours)": predict(m1, c, P1),
                "Model 2: predicted probability of the top half": predict(m2, c, P2),
                "Beyond the data?": "yes: " + "; ".join(outside) if outside else "no"})
scen = pd.DataFrame(out)
print(scen.round(4).to_string(index=False))
scen.round(4).to_csv(TABLES / "scenario_predictions.csv", index=False)
print("Saved output/tables/scenario_predictions.csv")

# Verify: case 1 worked out from both fitted equations
c = CASES.iloc[0]
for model, name, unit in ((m1, "Model 1", " h"), (m2, "Model 2", " (probability)")):
    b = model.params
    parts = [f"{b['const']:.4f}"] + [f"({b[p]:.4f} × {c[p]:g} = {b[p] * c[p]:.4f})" for p in P1]
    print(f"\n{name}, case {c['Case']}:\n  " + " + ".join(parts) + f" = {predict(model, c, P1):.4f}{unit}")
