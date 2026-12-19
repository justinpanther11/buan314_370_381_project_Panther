"""Tables, equations and figure copies for the static report (course Prompt 10.1).

Every number in the report's tables and equations comes from this script, read from the
saved files; none is typed by hand. Reads output/tables, documentation/codebook.md and
documentation/wrangling_log.md; writes LaTeX table files into report/static/tables and copies
the figures the report uses into report/static/figures. Changes no data.
Run:  py scripts/27_report_tables.py
"""
import re
import shutil
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
TABLES = ROOT / "output" / "tables"
FIGS = ROOT / "output" / "figures"
OUT = ROOT / "report" / "static" / "tables"
FIG_OUT = ROOT / "report" / "static" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
FIG_OUT.mkdir(parents=True, exist_ok=True)

# plain-English names for the model variables (words only, no numbers)
NAMES = {"(intercept)": "Intercept", "avg_past_pct": "Average past placement (0 = first, 1 = last)",
         "age": "Age (years)", "prior_ultras": "Prior ultras (count)", "female": "Female (1 = female, 0 = male)"}


def tex(s):
    """Escape text for LaTeX."""
    s = str(s)
    for a, b in (("\\", r"\textbackslash{}"), ("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"),
                 ("_", r"\_"), ("{", r"\{"), ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\^{}")):
        s = s.replace(a, b)
    return s


def num(x, d):
    return f"{x:,.{d}f}"


def write(name, text):
    (OUT / f"{name}.tex").write_text(text + "\n", encoding="utf-8")
    print(f"Wrote report/static/tables/{name}.tex")


def table(label, caption, cols, rows, align):
    body = "\n".join(" & ".join(r) + r" \\" for r in rows)
    return (f"\\begin{{table}}[htbp]\n\\centering\n\\caption{{{caption}}}\n\\label{{{label}}}\n\\small\n"
            f"\\begin{{tabular}}{{{align}}}\n\\toprule\n{' & '.join(cols)} \\\\\n\\midrule\n{body}\n"
            f"\\bottomrule\n\\end{{tabular}}\n\\end{{table}}")


def two(h):
    """A header cell that may break onto two lines."""
    return f"\\begin{{tabular}}[b]{{@{{}}c@{{}}}}{h}\\end{{tabular}}"


def pval(p):
    return "$<$0.001" if p < 0.001 else num(p, 3)


# ---------------------------------------------------------------- model estimates and equations
for model, file, target, unit, d in (
        ("model1", "model1_finish_time_estimates.csv", r"\widehat{\text{finish hours}}", "hours", 4),
        ("model2", "model2_top_half_estimates.csv", r"\widehat{P(\text{top half})}", "probability", 4)):
    est = pd.read_csv(TABLES / file)
    fit = pd.read_csv(TABLES / f"{model}_fit.csv").iloc[0]
    rows = [[tex(NAMES[v]), num(e, d), num(se, d), num(t, 2), pval(p)]
            for v, e, se, t, p in est[["Variable", "Estimate", "Standard error", "t", "p-value"]].itertuples(index=False)]
    title = ("Model 1: finish time in hours" if model == "model1"
             else "Model 2: top half (1 = yes, 0 = no), linear probability model")
    write(f"{model}_estimates", table(
        f"tab:{model}_estimates",
        f"{title}. Ordinary least squares on the {int(fit['Rows used']):,} rows with every model value known "
        f"({int(fit['Rows left out']):,} rows left out).",
        ["Predictor", "Estimate", "Standard error", "$t$", "$p$-value"], rows, "lrrrr"))
    b = dict(zip(est["Variable"], est["Estimate"]))
    t = [f" {'-' if b[v] < 0 else '+'} {abs(b[v]):.{d}f}\\,\\text{{{tex(short)}}}"
         for v, short in (("avg_past_pct", "avg past placement"), ("age", "age"),
                          ("prior_ultras", "prior ultras"), ("female", "female"))]
    write(f"{model}_equation", f"\\begin{{equation}}\\label{{eq:{model}}}\n\\begin{{split}}\n{target} &= {b['(intercept)']:.{d}f}{t[0]}{t[1]} \\\\\n"
                               f"&\\quad{t[2]}{t[3]}\n\\end{{split}}\n\\end{{equation}}")

# ---------------------------------------------------------------- fit of both models
f1 = pd.read_csv(TABLES / "model1_fit.csv").iloc[0]
f2 = pd.read_csv(TABLES / "model2_fit.csv").iloc[0]
n2 = int(f2["Rows used"])
write("model_fit", table(
    "tab:model_fit", "How well each model fits the rows it was fitted to.",
    ["Measure", "Model 1: finish time", "Model 2: top half"],
    [["R-squared", num(f1["R-squared"], 3), num(f2["R-squared"], 3)],
     ["Typical prediction error (RMSE)", f"{num(f1['RMSE (hours)'], 2)} hours", "--"],
     ["Rows used", f"{int(f1['Rows used']):,}", f"{n2:,}"],
     ["Share classified correctly at 0.5", "--", f"{num(f2['Share correct at 0.5 (%)'], 2)}\\%"],
     ["Always guessing the more common category", "--", f"{num(f2['Always guessing the more common category (%)'], 2)}\\%"],
     ["Smallest and largest prediction", "--", f"{num(f2['Smallest prediction'], 2)} to {num(f2['Largest prediction'], 2)}"],
     ["Predictions below 0", "--", f"{int(f2['Below 0']):,} ({num(100 * f2['Below 0'] / n2, 2)}\\%)"],
     ["Predictions above 1", "--", f"{int(f2['Above 1']):,} ({num(100 * f2['Above 1'] / n2, 2)}\\%)"]], "lrr"))

# ---------------------------------------------------------------- classification table
c = pd.read_csv(TABLES / "model2_confusion_table.csv", index_col=0)
write("model2_classification", table(
    "tab:model2_classification", f"Model 2: predicted against actual top half at the 0.5 cutoff ({int(c.values.sum()):,} rows).",
    ["", "Predicted: not top half", "Predicted: top half"],
    [["Actual: not top half", f"{c.iloc[0, 0]:,}", f"{c.iloc[0, 1]:,}"],
     ["Actual: top half", f"{c.iloc[1, 0]:,}", f"{c.iloc[1, 1]:,}"]], "lrr"))

# ---------------------------------------------------------------- scenario predictions
s = pd.read_csv(TABLES / "scenario_predictions.csv")
write("scenario_predictions", table(
    "tab:scenario_predictions", "Predictions from both models for four cases; no value lies outside the range of the data.",
    ["Case"] + [two(h) for h in ("Avg past\\\\placement", "Age", "Prior\\\\ultras", "Gender", "Finish\\\\time (h)", "P(top\\\\half)", "Beyond\\\\the data?")],
    [[tex(r.Case), num(r.avg_past_pct, 4), str(int(r.age)), str(int(r.prior_ultras)),
      "female" if r.female == 1 else "male", num(r[5], 2), num(r[6], 2), tex(r[7])]
     for r in s.itertuples(index=False)], "lrrrlrrl"))


# ---------------------------------------------------------------- codebook and wrangling log (appendices)
def md_rows(path):
    lines = [l for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("| ")]
    head = [c.strip() for c in lines[0].strip("|").split("|")]
    return head, [[c.strip() for c in l.strip("|").split("|")] for l in lines[1:] if not set(l) <= set("|- ")]


def longtable(label, caption, head, rows, spec):
    body = "\n".join(" & ".join(tex(c) for c in r) + r" \\" for r in rows)
    h = " & ".join(f"\\textbf{{{tex(x)}}}" for x in head)
    return (f"{{\\footnotesize\n\\begin{{longtable}}{{{spec}}}\n\\caption{{{caption}}}\\label{{{label}}}\\\\\n\\toprule\n{h} \\\\\n"
            f"\\midrule\n\\endfirsthead\n\\toprule\n{h} \\\\\n\\midrule\n\\endhead\n{body}\n\\bottomrule\n\\end{{longtable}}\n}}")


head, rows = md_rows(ROOT / "documentation" / "codebook.md")
keep = ["Name", "Label", "Units", "Observed (from the file)", "Missing"]
idx = [head.index(k) for k in keep]
code = [[r[i] for i in idx] for r in rows]
write("codebook", longtable("tab:codebook", "Codebook: every variable in the processed file.", keep, code,
                            "p{2.3cm}p{5.2cm}p{1.6cm}p{3.0cm}p{2.2cm}"))

key = ["finish_hours", "top_half", "avg_past_pct", "age", "prior_ultras", "female"]
krows = [[tex(r[0]), tex(r[1]), tex(r[3]), tex(r[4])] for r in code if r[0] in key]
write("key_variables", table("tab:key_variables", "The key variables (full definitions in Appendix~\\ref{app:codebook}).",
                             ["Variable", "Meaning", "Observed", "Missing"], krows,
                             "p{2.3cm}p{6.2cm}p{3.4cm}p{2.6cm}"))

head, rows = md_rows(ROOT / "documentation" / "wrangling_log.md")
write("wrangling_log", longtable("tab:wrangling_log", "Wrangling log: every cleaning step, in the order applied.",
                                 head[:5], [r[:5] for r in rows], "p{0.8cm}p{6.0cm}p{4.2cm}p{1.6cm}p{1.6cm}"))

# ---------------------------------------------------------------- figures the report uses
for name in ["fig05_finish_by_avg_past_placement", "fig07_age_by_top_half_and_gender",
             "fig08_top_half_by_prior_ultras", "fig09_finish_by_prior_ultras_and_age", "fig11_missing_vs_not",
             "fig12_correlation_heatmap", "model1_predicted_vs_actual", "model1_errors_vs_predicted",
             "model2_predicted_probability"]:
    shutil.copy2(FIGS / f"{name}.pdf", FIG_OUT / f"{name}.pdf")
    print(f"Copied output/figures/{name}.pdf to report/static/figures")
