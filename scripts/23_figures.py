"""
Report figures (course Part 7). One section per figure, numbered to match the
EDA sub-question. Each figure is saved in output/figures as PNG and PDF,
6.5 inches wide, and the table behind it is printed and saved in output/tables.

Reads only the processed data. Loads the project style (scripts/project_style.py).
Run:  py scripts/23_figures.py
"""
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from project_style import (use_style, COLORS, ORDER, INK, INK_SOFT, MISSING, MISSING_HATCH, SHARE, SHARE_DARK,
                           CORRELATION, lightness)

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
CODEBOOK = ROOT / "documentation" / "codebook.md"
FIGS = ROOT / "output" / "figures"
TABLES = ROOT / "output" / "tables"
SOURCE = ("Source: The big dataset of ultra-marathon running (Kaggle, aiaiaidavid), "
          "100-mile finishes, processed file hundred_mile_finishes.csv.")

pd.set_option("display.width", 200)
use_style()
df = pd.read_csv(DATA, low_memory=False)

# ---------------------------------------------------------------- labels and units from the codebook
LABEL, UNIT = {}, {}
for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 11 and cells[0] not in ("Name", "---"):
        LABEL[cells[0]] = cells[1].split("Justin's label: ")[-1].replace(" (numeric target)", "")
        UNIT[cells[0]] = cells[3]


def caption(ax, text):
    """Caption under the x-axis label: what is shown, the rows, and the data source."""
    ax.annotate(textwrap.fill(f"{text} {SOURCE}", 105), xy=(-0.12, 0),
                xycoords=("axes fraction", ax.xaxis.label), xytext=(0, -10),
                textcoords="offset points", ha="left", va="top", fontsize=8.5, color=INK_SOFT)


def save(fig, name):
    for ext in ("png", "pdf"):
        fig.savefig(FIGS / f"{name}.{ext}")
    plt.close(fig)
    print(f"Saved output/figures/{name}.png and .pdf")


# ================================================================ Figure 5
# Sub-question 5: do runners with a lower (faster) average past placement
# finish in fewer hours?
# Same tenths as scripts/18_explore.py (table q05b).
df["avg_tenth"] = pd.cut(df["avg_past_pct"], np.linspace(0, 1, 11), include_lowest=True,
                         labels=ORDER["avg_tenth"])
rows = df.dropna(subset=["avg_tenth", "finish_hours"])
fig5 = (rows.groupby("avg_tenth", observed=False)["finish_hours"]
            .agg(rows="count", median="median")
            .reindex(ORDER["avg_tenth"]))
fig5.index.name = "Average past placement (tenth)"
fig5.columns = ["Rows", "Median finish hours"]
print("\nFigure 5: table behind the figure")
print(fig5.round(2).to_string())
print(f"Total rows shown: {fig5['Rows'].sum():,}")
fig5.round(4).to_csv(TABLES / "fig05_summary.csv")

title = ("Median finish time rose from 22.16 h for the best tenth of past placement "
         "(n = 8,858) to 29.60 h for the worst (n = 2,620). It climbed steeply up to "
         "the 0.4–0.5 tenth (28.14 h) and then flattened.")

fig, ax = plt.subplots(figsize=(6.5, 5.4))
x = np.arange(len(fig5))
heights = fig5["Median finish hours"].to_numpy()
ax.bar(x, heights, width=0.8, color=[COLORS["avg_tenth"][t] for t in fig5.index])

# Fix 5 (review): tick labels flat, on two lines, with "to" instead of a hyphen
ax.set_xticks(x, [t.replace("-", " to\n") for t in fig5.index], fontsize=10)
# Fix 1 (review): plain-words axis label, built from the codebook definition of race_pct
# ("Place in the race as a share of finishers ... (small = faster)")
ax.set_xlabel("Average place in earlier races, as a share of finishers\n"
              "(near 0 = first, 1 = last), in tenths")
ax.set_ylabel(f"Median {LABEL['finish_hours'].replace(' in hours', '').lower()} "
              f"({UNIT['finish_hours']})")
top = heights.max()
ax.set_ylim(0, top * 1.25)
ax.grid(axis="x", visible=False)

# Fix 2 (review): two brackets above the bars give the size of the climb up to the
# 0.4-0.5 tenth and of the rise after it, so the bend can be read without guessing
bend = ORDER["avg_tenth"].index("0.4-0.5")
y_br = top * 1.13
for a, b in ((0, bend), (bend, len(fig5) - 1)):
    ax.plot([a, a, b, b], [y_br - 0.5, y_br, y_br, y_br - 0.5], color=INK_SOFT, lw=1.2)
    # (differences of the rounded medians, so they add up with the numbers the reader sees)
    ax.text((a + b) / 2, y_br + 0.3, f"+{round(heights[b], 2) - round(heights[a], 2):.2f} h", ha="center",
            va="bottom", fontsize=11, color=INK)

# Fix 3 (review): each value label has a thin line pointing to its own bar
lab = dict(textcoords="data", fontsize=10.5, color=INK, fontweight="bold", va="bottom",
           arrowprops=dict(arrowstyle="-", color=INK_SOFT, lw=1, shrinkA=2, shrinkB=2))
ax.annotate(f"{heights[0]:.2f} h, n = {fig5['Rows'].iloc[0]:,}", (x[0], heights[0]),
            xytext=(x[0] - 0.4, heights[:4].max() + 0.7), ha="left", **lab)
ax.annotate(f"{heights[-1]:.2f} h, n = {fig5['Rows'].iloc[-1]:,}", (x[-1], heights[-1]),
            xytext=(x[-1] + 0.4, top + 1.2), ha="right", **lab)

# Fix 4 (review): same words, lighter type (12 pt, not bold) so the title takes less room
ax.set_title(textwrap.fill(title, 72), fontsize=12, fontweight="normal", loc="left")
caption(ax, f"Blue = better than the middle of the field in earlier races (0.0–0.5), red = worse "
            f"(0.5–1.0). Rows shown: {fig5['Rows'].sum():,} finishers with both a finish time and "
            f"an average past placement (runners with no earlier ranked race are left out).")
save(fig, "fig05_finish_by_avg_past_placement")


# ================================================================ Figure 9
# Sub-question 9: does the link between prior ultras and finish time hold in every
# age band, or only overall?
# Same groups as scripts/18_explore.py (table q09).
PRIOR_ORDER = ["0", "1-4", "5-9", "10-24", "25-49", "50+"]
df["prior_band"] = pd.cut(df["prior_ultras"], [-0.5, 0.5, 4.5, 9.5, 24.5, 49.5, np.inf],
                          labels=PRIOR_ORDER)
df["age_band"] = pd.cut(df["age"], [0, 29.5, 39.5, 49.5, 59.5, np.inf], labels=ORDER["age_band"])
rows9 = df.dropna(subset=["prior_band", "age_band", "finish_hours"])
g9 = rows9.groupby(["age_band", "prior_band"], observed=False)["finish_hours"]
med9 = g9.median().unstack().reindex(index=ORDER["age_band"], columns=PRIOR_ORDER)
n9 = g9.count().unstack().reindex(index=ORDER["age_band"], columns=PRIOR_ORDER)
drop9 = (med9["0"] - med9["50+"]).round(2)        # drop in median hours from 0 to 50+

print("\nFigure 9: median finish hours (rows) by age group and prior ultras")
table9 = med9.map("{:.2f}".format) + " (" + n9.astype(int).map("{:,}".format) + ")"
table9["Drop 0 to 50+ (h)"] = drop9
table9.index.name, table9.columns.name = "Age group", "Prior ultras"
print(table9.to_string())
print(f"Total rows shown: {int(n9.values.sum()):,}; smallest group: "
      f"{n9.stack().idxmin()[0]} with {n9.stack().idxmin()[1]} prior ultras "
      f"(n = {int(n9.values.min()):,})")
long9 = pd.DataFrame({"Rows": n9.stack(), "Median finish hours": med9.stack().round(4)})
long9.index.names = ["Age group", "Prior ultras"]
long9.to_csv(TABLES / "fig09_summary.csv")

title9 = ("The link between prior ultras and finish time held in every age group, but the drop from 0 to 50+ prior ultras was largest for "
          "30–39 (2.65 h) and smallest for 60+ (0.14 h); under 30: 1.97 h, 40–49: 1.78 h, "
          "50–59: 0.67 h.")
FOCUS = ("30-39", "60+")                           # the comparison the reader sees first

fig, ax = plt.subplots(figsize=(6.5, 5.2))
x9 = np.arange(len(PRIOR_ORDER))
for age in ORDER["age_band"]:
    focus = age in FOCUS
    ax.plot(x9, med9.loc[age], color=COLORS["age_band"][age], marker="o",
            lw=3 if focus else 1.5, ms=8 if focus else 5, zorder=3 if focus else 2)
    # Fix 4 (review): every line is named at its right end, so no colors need matching
    # Fix 2 (review): the drop is given in hours and as a percent of the 0-group median
    change = -drop9[age]                           # change from 0 to 50+ (negative = faster)
    pct = 100 * change / med9.loc[age, "0"]
    sign = "−" if change < 0 else "+"
    ax.annotate(f"{age.replace('-', '–')}: {sign}{abs(change):.2f} h ({sign}{abs(pct):.1f}%)",
                (x9[-1], med9.loc[age, "50+"]), xytext=(8, 0), textcoords="offset points",
                va="center", fontsize=10.5, fontweight="bold" if focus else "normal", color=INK)
# Fix 3 (review): the smallest group is labeled where it is drawn
small_age, small_prior = n9.stack().idxmin()
ax.annotate(f"n = {int(n9.values.min()):,}", (PRIOR_ORDER.index(small_prior), med9.loc[small_age, small_prior]),
            xytext=(-6, 6), textcoords="offset points", ha="right", fontsize=9.5, color=INK_SOFT)
ax.set_xticks(x9, [p.replace("-", "–") for p in PRIOR_ORDER])
ax.set_xlim(-0.3, len(PRIOR_ORDER) - 1 + 2.4)      # room on the right for the line names
ax.set_xlabel(textwrap.fill(f"{LABEL['prior_ultras']} ({UNIT['prior_ultras']}, grouped)", 60))
ax.set_ylabel(f"Median {LABEL['finish_hours'].replace(' in hours', '').lower()} "
              f"({UNIT['finish_hours']})")
ax.grid(axis="x", visible=False)
ax.set_ylim(np.floor(np.nanmin(med9.values) - 0.3), np.nanmax(med9.values) + 0.2)
ax.set_title(textwrap.fill(title9, 72), fontsize=12, fontweight="normal", loc="left")
# Fixes 2 and 5 (review): the caption says where the axis starts and that groups differ in width
caption(ax, f"Lines: median finish time per age group, named at the right end with the change from 0 to "
            f"50+ prior ultras. The vertical axis starts at {ax.get_ylim()[0]:.0f} h, not 0. Each step is "
            f"one prior-ultras group; the groups differ in width (1–4 is 4 races, 10–24 is 15). "
            f"Rows shown: {int(n9.values.sum()):,} finishers with a finish time and a known age; the "
            f"smallest point is {small_age.replace('-', '–')} with {small_prior} prior ultras "
            f"(n = {int(n9.values.min()):,}).")
save(fig, "fig09_finish_by_prior_ultras_and_age")


# ================================================================ Figure 7
# Sub-question 7: did top-half finishers differ in age from the rest?
# Same numbers as table q07_check2b (scripts/20_check_q7_gender.py).
rows7 = df.dropna(subset=["age", "top_half"])
ALL_GRAY = "#7a7a7a"                              # neutral gray for "all finishers" (not a gender)
GROUPS7 = [("All finishers", rows7, ALL_GRAY),
           ("Men", rows7[rows7["female"] == 0], COLORS["gender"]["Male"]),
           ("Women", rows7[rows7["female"] == 1], COLORS["gender"]["Female"])]
HALVES = [(1, "Top half"), (0, "Not top half")]

def whisker_ends(a):
    """Lowest and highest age within 1.5 x IQR of the box (the usual box-plot rule)."""
    q1, q3 = a.quantile(0.25), a.quantile(0.75)
    inside = a[(a >= q1 - 1.5 * (q3 - q1)) & (a <= q3 + 1.5 * (q3 - q1))]
    return inside.min(), inside.max()


stats7 = []
for name, d, _ in GROUPS7:
    for code, half in HALVES:
        a = d.loc[d["top_half"] == code, "age"]
        stats7.append({"Group": name, "Finish": half, "Rows": len(a), "Mean age": a.mean(),
                       "25th percentile": a.quantile(0.25), "Median age": a.median(),
                       "75th percentile": a.quantile(0.75),
                       "Lower whisker": whisker_ends(a)[0], "Upper whisker": whisker_ends(a)[1]})
stats7 = pd.DataFrame(stats7).set_index(["Group", "Finish"])
gap7 = (stats7.xs("Top half", level="Finish")["Mean age"]
        - stats7.xs("Not top half", level="Finish")["Mean age"]).round(2)
print("\nFigure 7: age by top half and gender")
print(stats7.round(2).to_string())
print("Gap in mean age (top half minus not):", ", ".join(f"{g} {v:+.2f}" for g, v in gap7.items()))
print(f"Total rows shown: {len(rows7):,}")
stats7.round(4).to_csv(TABLES / "fig07_summary.csv")

title7 = ("Top-half finishers were younger by 3.12 years (mean 41.31, n = 89,821, vs 44.43, "
          "n = 91,142), and the gap held for both men (−3.37) and women (−2.69).")

n_all = int(stats7.loc["All finishers", "Rows"].sum())
n_men = int(stats7.loc["Men", "Rows"].sum())
n_women = int(stats7.loc["Women", "Rows"].sum())

fig, ax = plt.subplots(figsize=(6.5, 5.8))
pos, ticks = [], []
for gi, (name, _, color) in enumerate(GROUPS7):
    xs, means = [], []
    for hi, (code, half) in enumerate(HALVES):
        p = gi * 3 + hi                            # two boxes per group, a gap between groups
        s7 = stats7.loc[(name, half)]
        ax.bxp([dict(q1=s7["25th percentile"], med=s7["Median age"], q3=s7["75th percentile"],
                     whislo=s7["Lower whisker"], whishi=s7["Upper whisker"])],
               positions=[p], widths=0.7, showfliers=False, patch_artist=True,
               boxprops=dict(facecolor=color if code == 1 else "white", edgecolor=color, lw=2),
               medianprops=dict(color="white" if code == 1 else color, lw=2.5),
               whiskerprops=dict(color=color, lw=1.5), capprops=dict(color=color, lw=1.5))
        xs.append(p)
        means.append(s7["Mean age"])
        pos.append(p)
        # fix 5: the number of runners under each box
        ticks.append(("Top\nhalf" if code == 1 else "Not top\nhalf") + f"\n{int(s7['Rows']):,}")
    # fix 3: smaller mean dots leave the median line visible
    ax.plot(xs, means, "o", ms=6, mfc="white", mec=INK, mew=1.5, zorder=5)

# fix 2: each label says what its number is, all at one height above the highest whisker
label_y = stats7["Upper whisker"].max() + 3
for gi, (name, _, _) in enumerate(GROUPS7):
    ax.annotate(name, (gi * 3 + 0.5, label_y), xytext=(0, 14), textcoords="offset points",
                ha="center", va="bottom", fontsize=10.5, color=INK, fontweight="bold")
    ax.text(gi * 3 + 0.5, label_y, f"mean gap {gap7[name]:+.2f} years".replace("-", "−"),
            ha="center", va="bottom", fontsize=9.5, color=INK)
# fix 4: a dashed line sets "all finishers" apart from the two gender groups
ax.axvline(2, color=INK_SOFT, lw=1, ls=(0, (4, 3)))

ax.set_xticks(pos, ticks, fontsize=9.5)
ax.set_xlabel(f"{LABEL['top_half'].split(':')[0]}\n(the number is the runners in each box)")
ax.set_ylabel(f"{LABEL['age'].split(':')[0]} ({UNIT['age']})")
ax.set_ylim(ax.get_ylim()[0], label_y + 9)
ax.grid(axis="x", visible=False)
ax.set_title(textwrap.fill(title7, 72), fontsize=12, fontweight="normal", loc="left")
caption(ax, f"Filled box = top half; white box = not. White dot = mean age; line across the box "
            f"= median. Boxes span the middle 50% of ages; whiskers "
            f"reach 1.5 x the box height (single ages beyond them are not drawn). All finishers = "
            f"men and women together; men are {n_men / n_all:.0%} of them ({n_men:,} of {n_all:,}). "
            f"Rows shown: {n_all:,} finishers with a known age (men {n_men:,}, women {n_women:,}).")
save(fig, "fig07_age_by_top_half_and_gender")


# ================================================================ Figure 11
# Sub-question 11: are finishers missing an average past placement or an age different from the rest?
# Same rules as table q11a (scripts/18_explore.py): median over rows with a finish time,
# share over rows with top half known.
VARS11 = [("avg_past_pct", "Average past\nplacement"), ("age", "Age")]
stats11 = []
for col, short in VARS11:
    for missing in (True, False):
        d = df[df[col].isna() == missing]
        t = d["top_half"].dropna()
        stats11.append({"Variable": short.replace("\n", " "), "Group": "missing" if missing else "not missing",
                        "Rows": d["finish_hours"].notna().sum(),
                        "Median finish time (h)": d["finish_hours"].median(),
                        "Rows (top half known)": len(t), "Share in the top half (%)": 100 * t.mean()})
stats11 = pd.DataFrame(stats11).set_index(["Variable", "Group"])
# fix 1: the figure for all finishers, drawn as a reference line in each panel
overall11 = {"Median finish time (h)": df["finish_hours"].median(),
             "Share in the top half (%)": 100 * df["top_half"].dropna().mean()}
n11 = int(df["finish_hours"].notna().sum())
n11_top = int(df["top_half"].notna().sum())
both11 = int((df["avg_past_pct"].isna() & df["age"].isna() & df["finish_hours"].notna()).sum())
print("\nFigure 11: finishers missing a value against the rest")
print(stats11.round(2).to_string())
print(f"All finishers: median {overall11['Median finish time (h)']:.2f} h (n = {n11:,}), "
      f"{overall11['Share in the top half (%)']:.2f}% in the top half (n = {n11_top:,})")
print(f"Missing both values: {both11:,}")
print(f"Total rows shown: {n11:,} finishers with a finish time")
stats11.round(4).to_csv(TABLES / "fig11_summary.csv")

# fix 3: a shorter title; the eight numbers are on the dots
title11 = ("Finishers missing an average past placement or an age were slower and less often in the "
           "top half than the rest; those missing an age were slowest (median 30.26 h, n = 2,577).")


def missing_dot(ax, x, y):
    """fix 5: the project's missing-value look, gray with white stripes, with a dark outline."""
    ax.scatter([x], [y], s=11 ** 2, facecolor=MISSING, hatch=MISSING_HATCH, edgecolor="white",
               linewidth=0, zorder=3)
    ax.scatter([x], [y], s=11 ** 2, facecolor="none", edgecolor=INK, linewidth=1.5, zorder=4)


fig, axes = plt.subplots(1, 2, figsize=(6.5, 5.4), sharey=True)
PANELS11 = [("Median finish time (h)", "Rows", f"Median {LABEL['finish_hours'].replace(' in hours', '').lower()} ({UNIT['finish_hours']})",
             "{:.2f} h", " h"),
            ("Share in the top half (%)", "Rows (top half known)", "Share in the top half of the race (%)",
             "{:.2f}%", " points")]
for ax, (measure, rows_col, xlabel, fmt, unit) in zip(axes, PANELS11):
    lo, hi = stats11[measure].min(), stats11[measure].max()
    pad = (hi - lo) * 0.45
    panel_range = (lo - pad, hi + pad)
    ax.set_xlim(*panel_range)
    for row, (col, short) in enumerate(VARS11):
        y = len(VARS11) - 1 - row                        # first variable on top
        name = short.replace("\n", " ")
        miss, rest = stats11.loc[(name, "missing")], stats11.loc[(name, "not missing")]
        ax.plot([miss[measure], rest[measure]], [y, y], "-", color="#cfcfcf", lw=3, zorder=1)
        ax.plot(rest[measure], y, "o", ms=11, color=INK, zorder=3)
        missing_dot(ax, miss[measure], y)
        # fix 2: the gap in plain units (and as a share of the rest's value) above the missing dot
        # (gap from the two-decimal values, so it matches the numbers printed beside the dots)
        gap = round(miss[measure], 2) - round(rest[measure], 2)
        # each label runs toward the side of the panel with more room, so none leaves its panel
        box = dict(facecolor="white", edgecolor="none", pad=0.6)   # hides the dashed line behind text
        mid = sum(panel_range) / 2

        def side(x):
            return ("left", -8) if x < mid else ("right", 8)

        ha, dx = side(miss[measure])
        ax.annotate(f"{fmt.format(miss[measure])}, n = {int(miss[rows_col]):,}\n"
                    f"{gap:+.2f}{unit} ({gap / round(rest[measure], 2):+.1%})".replace("-", "−"),
                    (miss[measure], y), xytext=(dx, 11), textcoords="offset points",
                    ha=ha, va="bottom", fontsize=8.5, color=INK, bbox=box)
        ha, dx = side(rest[measure])
        ax.annotate(f"{fmt.format(rest[measure])}, n = {int(rest[rows_col]):,}", (rest[measure], y),
                    xytext=(dx, -11), textcoords="offset points",
                    ha=ha, va="top", fontsize=8.5, color=INK, bbox=box)
    ref = overall11[measure]
    ax.axvline(ref, color=INK_SOFT, lw=1, ls=(0, (4, 3)), zorder=0)
    ax.annotate(f"All finishers\n{fmt.format(ref)}", (ref, 1), xycoords=("data", "axes fraction"),
                xytext=(0, 3), textcoords="offset points", ha="center", va="bottom", fontsize=8.5,
                color=INK_SOFT)
    # fix 2: say on the axis itself that it does not start at 0
    ax.set_xlabel(f"{xlabel}\n(axis starts at {ax.get_xlim()[0]:.0f}, not 0)", fontsize=10)
    ax.tick_params(axis="x", labelsize=10)
    ax.grid(axis="y", visible=False)
axes[0].set_yticks(range(len(VARS11)), [s for _, s in VARS11][::-1], fontsize=11)
axes[0].set_ylim(-0.6, len(VARS11) - 0.25)
legend_missing = axes[0].scatter([], [], s=10 ** 2, facecolor=MISSING, hatch=MISSING_HATCH,
                                 edgecolor=INK, linewidth=1.2, label="Value missing")
axes[0].plot([], [], "o", ms=10, color=INK, ls="", label="Value present (the rest)")
fig.legend(loc="upper left", bbox_to_anchor=(0.12, 0.855), ncol=2, fontsize=10, frameon=False)
fig.suptitle(textwrap.fill(title11, 72), fontsize=12, x=0.02, ha="left", y=0.99)
fig.subplots_adjust(top=0.74, wspace=0.12)
# fix 4: say that the rows overlap and that "the rest" differs by row
caption(axes[0], f"Each row compares finishers missing that value with the rest. The rows overlap: "
                 f"{both11:,} finishers are missing both values, and \"the rest\" is a different group in "
                 f"each row. Dashed line = all finishers. Average past placement = avg_past_pct in the "
                 f"codebook (0 = first in every earlier race, 1 = last). Rows shown: {n11:,} finishers "
                 f"with a finish time.")
save(fig, "fig11_missing_vs_not")


# ================================================================ Figure 8
# Sub-question 8: does the share of finishers in the top half rise with the number of prior ultras?
# Same groups as figure 9 and the same rule as table q08 (rows with top half known).
rows8 = df.dropna(subset=["top_half"])
g8 = rows8.groupby("prior_band", observed=False)["top_half"]
stats8 = pd.DataFrame({"Rows (top half known)": g8.size(),
                       "Rows in the top half": g8.sum().astype(int)}).reindex(PRIOR_ORDER)
stats8["Share in the top half (%)"] = 100 * stats8["Rows in the top half"] / stats8["Rows (top half known)"]
stats8.index.name = "Prior ultras (group)"
overall8 = 100 * rows8["top_half"].mean()
print("\nFigure 8: share in the top half by prior ultras")
print(stats8.round(2).to_string())
print(f"All finishers: {overall8:.2f}% in the top half (n = {len(rows8):,})")
stats8.round(4).to_csv(TABLES / "fig08_summary.csv")

title8 = ("The top-half share rose from 38.79% at 0 prior ultras (n = 11,985) to a peak of 53.31% at "
          "10–24 (n = 51,141), then fell to 46.74% at 50+ (n = 14,085).")

share8 = stats8["Share in the top half (%)"]
peak8 = PRIOR_ORDER.index(share8.idxmax())
x8 = np.arange(len(PRIOR_ORDER))
fig, ax = plt.subplots(figsize=(6.5, 5.2))
# fix 1: olive, not gray (gray means "missing" in this project); the peak group in dark olive
colors8 = [SHARE] * len(PRIOR_ORDER)
colors8[peak8] = SHARE_DARK
ax.bar(x8, share8, width=0.7, color=colors8, zorder=2)
for xi, v in zip(x8, share8):
    # fix 5: a white box behind each value so the dashed line never touches it
    ax.text(xi, v + 0.8, f"{v:.2f}%", ha="center", va="bottom", fontsize=9.5, color=INK,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.4), zorder=4)
# the share for all finishers, as a reference
ax.axhline(overall8, color=INK_SOFT, lw=1, ls=(0, (4, 3)), zorder=3)
ax.text(-0.45, overall8 + 0.6, f"All finishers {overall8:.2f}%", ha="left", va="bottom",
        fontsize=8.5, color=INK_SOFT, bbox=dict(facecolor="white", edgecolor="none", pad=0.5), zorder=4)
# two brackets: the rise to the peak and the fall after it (from the two-decimal values)
top8 = share8.max() + 8


def change8(a, b):
    return round(share8.iloc[b], 2) - round(share8.iloc[a], 2)


def bracket(a, b, y, note=""):
    ax.plot([a, a, b, b], [y - 1, y, y, y - 1], color=INK, lw=1.2, zorder=3)
    ax.text((a + b) / 2, y + 0.6, f"{change8(a, b):+.2f} points".replace("-", "−"), ha="center",
            va="bottom", fontsize=10, color=INK, fontweight="bold")
    if note:
        ax.text((a + b) / 2, y - 1.4, note.replace("-", "−"), ha="center", va="top", fontsize=8.5,
                color=INK, bbox=dict(facecolor="white", edgecolor="none", pad=0.4), zorder=4)


last8 = len(PRIOR_ORDER) - 1
bracket(0, peak8, top8)
# fix 3: the fall is split step by step, so 25-49 is not skipped
steps8 = ", then ".join(f"{change8(i, i + 1):+.2f}" for i in range(peak8, last8))
bracket(peak8, last8, top8, f"({steps8})")
ax.set_ylim(0, top8 + 6)
ax.set_xticks(x8, [f"{p.replace('-', '–')}\n{int(n):,}" for p, n in
                   zip(PRIOR_ORDER, stats8["Rows (top half known)"])], fontsize=10)
# fix 2: say on the axis that the groups are not equal in width
ax.set_xlabel(textwrap.fill(f"{LABEL['prior_ultras']} ({UNIT['prior_ultras']}, grouped)", 60)
              + "\n(groups are not equal: 1, 4, 5, 15 and 25 values, then 50 or more;"
              + "\nthe number under each group is its finishers)", fontsize=10.5)
ax.set_ylabel("Share in the top half of the race (%)")
ax.grid(axis="x", visible=False)
# fix 5: no line break inside "n = 14,085" (non-breaking spaces)
ax.set_title(textwrap.fill(title8.replace("n = ", "n\u00a0=\u00a0"), 72), fontsize=12,
             fontweight="normal", loc="left")
# fix 4: "points" means percentage points, not percent
caption(ax, f"Bars start at 0. Darker bar = the highest share. Dashed line = all finishers. Brackets "
            f"give the change in percentage points (38.79% to 53.31% is +14.52 points; as a percent of "
            f"38.79 it would be +37.4%). Rows shown: {len(rows8):,} finishers with a top-half value.")
save(fig, "fig08_top_half_by_prior_ultras")


# ================================================================ Figure 12
# Sub-question 12: which of the statement's numeric variables move together with finish time
# and with the top half? Same pairwise rule as table q12a in scripts/18_explore.py: each pair
# uses every row where both values are known.
from matplotlib.colors import LinearSegmentedColormap, to_hex

VARS12 = ["finish_hours", "top_half", "age", "prior_ultras", "avg_past_pct"]
corr12 = df[VARS12].corr()
known12 = df[VARS12].notna().astype(int)
rows12 = known12.T @ known12                       # rows where both values of a pair are known

pairs12 = pd.DataFrame([{"Variable 1": LABEL[a], "Variable 2": LABEL[b],
                         "Correlation": corr12.loc[a, b], "Rows": int(rows12.loc[a, b])}
                        for i, a in enumerate(VARS12) for b in VARS12[i + 1:]])
print("\nFigure 12: correlation for every pair (each uses the rows where both values are known)")
print(pairs12.round(4).to_string(index=False))
pairs12.round(4).to_csv(TABLES / "fig12_summary.csv", index=False)


def short12(v, width):
    """The codebook label up to its first colon or comma, wrapped, with the unit from the codebook."""
    name = LABEL[v].split(":")[0].split(",")[0]
    unit = {"top_half": "1 = yes, 0 = no", "avg_past_pct": "0 = first, 1 = last"}.get(v, UNIT[v])
    return textwrap.fill(name, width) + f"\n({unit})"


title12 = ("The strongest pair not built from each other was average past placement and top half, "
           "−0.51 (n = 170,627); average past placement and finish time were 0.31 (n = 170,627), "
           "and the closest to 0 was top half and prior ultras, −0.002 (n = 183,540).")

cmap12 = LinearSegmentedColormap.from_list("correlation", CORRELATION)
fig, ax = plt.subplots(figsize=(6.5, 6.6))
im = ax.imshow(corr12.values, cmap=cmap12, vmin=-1, vmax=1)
for i in range(len(VARS12)):
    for j in range(len(VARS12)):
        v = corr12.values[i, j]
        ink = "white" if lightness(to_hex(cmap12((v + 1) / 2))) < 0.6 else INK
        ax.text(j, i, f"{v:.2f}".replace("-", "−"), ha="center", va="center", fontsize=11, color=ink)
# x labels flat and narrow so neighbours never overlap; y labels a little wider
ax.set_xticks(range(len(VARS12)), [short12(v, 13) for v in VARS12], fontsize=7.5, va="top")
ax.set_yticks(range(len(VARS12)), [short12(v, 20) for v in VARS12], fontsize=8)
ax.grid(False)
for side in ("left", "bottom"):
    ax.spines[side].set_visible(False)
ax.tick_params(length=0)
bar = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03, ticks=[-1, -0.5, 0, 0.5, 1])
bar.ax.set_yticklabels(["−1", "−0.5", "0", "0.5", "1"], fontsize=9)
bar.set_label("Correlation (blue = negative, red = positive)", fontsize=9.5)
bar.outline.set_visible(False)
ax.set_xlabel(" ")                                   # anchor for the caption
ax.set_title(textwrap.fill(title12.replace("n = ", "n\u00a0=\u00a0"), 72), fontsize=12,
             fontweight="normal", loc="left")
caption(ax, f"Each cell is the Pearson correlation for one pair, using every row where both values "
            f"are known, so the rows differ by pair: {pairs12['Rows'].min():,} to "
            f"{pairs12['Rows'].max():,} (each pair's rows are in fig12_summary.csv). "
            f"0 = no straight-line link; the diagonal is each variable with itself (1).")
save(fig, "fig12_correlation_heatmap")

# ---------------------------------------------------------------- Figure 12, dot chart (report version)
# Chosen 2026-12-16 after the 7.3 review: the dot chart goes in the report because every pair in the
# finding is a target with a predictor; the heat map above is kept for Part 8 (predictors with each other).
TARGETS12 = ["finish_hours", "top_half"]
PREDICTORS12 = ["age", "prior_ultras", "avg_past_pct"]
dots12 = pairs12[pairs12["Variable 1"].isin([LABEL[t] for t in TARGETS12])
                 & pairs12["Variable 2"].isin([LABEL[p] for p in PREDICTORS12])]
print("\nFigure 12 (dot chart): each target with each predictor")
print(dots12.round(4).to_string(index=False))


def r_text(v):
    """Two decimals, or three when two would round to 0.00; a real minus sign."""
    return (f"{v:.3f}" if abs(v) < 0.005 else f"{v:.2f}").replace("-", "−")


NAMES12 = {"age": "Age (years)", "prior_ultras": "Prior ultras (races)",
           "avg_past_pct": "Average past placement\n(0 = first, 1 = last)"}
fig, axes = plt.subplots(1, 2, figsize=(6.5, 5.0), sharey=True)
fig.subplots_adjust(top=0.70, wspace=0.12)       # room above the panels for the title
y12 = np.arange(len(PREDICTORS12))[::-1]               # average past placement at the bottom, near the x-axis
for ax, t in zip(axes, TARGETS12):
    ax.axvline(0, color=INK_SOFT, lw=1, zorder=1)
    for yi, p in zip(y12, PREDICTORS12):
        v = corr12.loc[t, p]
        ax.hlines(yi, 0, v, color="#cfcfcf", lw=2, zorder=2)                     # stem from 0
        ax.scatter(v, yi, s=90, color=cmap12((v + 1) / 2), edgecolor=INK, lw=0.8, zorder=3)
        ax.text(v, yi + 0.2, r_text(v), ha="center", va="bottom", fontsize=10, color=INK)
    ax.set_xlim(-1, 1)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1], ["−1", "−0.5", "0", "0.5", "1"], fontsize=9.5)
    ax.set_ylim(-0.6, len(PREDICTORS12) - 0.3)
    ax.set_title(short12(t, 22), fontsize=9.5, fontweight="bold", loc="left")
    ax.grid(axis="y", visible=False)
axes[0].set_yticks(y12, [f"{NAMES12[p]}\nn = {int(rows12.loc['finish_hours', p]):,}" for p in PREDICTORS12],
                   fontsize=9)
fig.supxlabel("Correlation with the target (0 = no straight-line link)", fontsize=10.5, y=0.02)
axes[0].set_xlabel(" ")                                   # anchor for the caption
fig.suptitle(textwrap.fill(title12.replace("n = ", "n\u00a0=\u00a0"), 72), fontsize=12,
             x=0.02, ha="left", va="top", y=0.99)
caption(axes[0], "Each dot is the Pearson correlation of a target with one predictor, using every row "
                 "where both are known (n under each predictor; the same for both targets). For average "
                 "past placement a lower number is better, so a negative value with the top half means "
                 "runners with better past placements were more often in the top half.")
save(fig, "fig12_correlations_with_targets")
