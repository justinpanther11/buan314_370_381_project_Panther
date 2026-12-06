"""Step 11 (course Prompt 5.1): audit the raw data before touching anything.

Profiles every column and lists every problem found, with counts and three example rows,
and saves the result as documentation/data_audit.md.

Report only: fixes nothing, drops nothing, saves no data file.
Privacy: example rows leave out "Athlete club", because that column sometimes holds a person's name.
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"
OUT = ROOT / "documentation" / "data_audit.md"

KEY = ["Athlete ID", "Event name", "Event dates", "Event distance/length"]   # one row = one athlete in one race
RACE = ["Event name", "Event dates", "Event distance/length"]
STATED_FIRST, STATED_LAST = 1798, 2022                                        # period stated by the publisher
SHOW = [c for c in pd.read_csv(RAW, nrows=0).columns if c != "Athlete club"]  # columns shown in example rows

df = pd.read_csv(RAW, low_memory=False)
n = len(df)
md = ["# Data audit (raw data before cleaning)", "",
      f"Written by scripts/11_audit.py (course Prompt 5.1). File: data/raw/{RAW.name}; {n:,} rows; "
      f"{df.shape[1]} columns. Report only: nothing was fixed, dropped or saved.", "",
      "Example rows leave out Athlete club, because that column sometimes holds a person's name.", ""]


def table(frame):
    """A small data frame as a markdown table (no extra packages needed)."""
    cols = list(frame.columns)
    rows = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in frame.iterrows():
        rows.append("| " + " | ".join(str(v).replace("|", "/") for v in r) + " |")
    return rows


# ---------------------------------------------------------------- 1. Column profile
md += ["## 1. Column profile", ""]
profile = []
for col in df.columns:
    s = df[col]
    row = {"Column": col, "Type": str(s.dtype),
           "Missing (%)": f"{s.isna().mean():.2%} ({s.isna().sum():,})",
           "Distinct values": f"{s.nunique():,}"}
    if pd.api.types.is_numeric_dtype(s):
        row["Min / median / mean / max"] = f"{s.min():,} / {s.median():,} / {s.mean():,.2f} / {s.max():,}"
        row["Most common values (count)"] = "(numeric)"
    else:
        row["Min / median / mean / max"] = "(text)"
        if col == "Athlete club":
            row["Most common values (count)"] = "not shown (may hold personal names)"
        else:
            top = s.value_counts().head(5)
            row["Most common values (count)"] = "; ".join(f"{k} ({v:,})" for k, v in top.items())
    profile.append(row)
profile = pd.DataFrame(profile)
md += table(profile) + [""]
print(profile.to_string(index=False), "\n")

# ---------------------------------------------------------------- 2. Problems
problems = []          # (group, problem, count, mask, example rows, extra note)


def add(group, name, mask, examples=None, note=None):
    """examples: row numbers to show; if None, the first three rows with the problem."""
    problems.append((group, name, int(mask.sum()), mask, examples, note))


# Helper columns, built in memory only (the file is not changed)
speed = pd.to_numeric(df["Athlete average speed"], errors="coerce")
age = df["Year of event"] - df["Athlete year of birth"]
perf = df["Athlete performance"].astype(str).str.strip()
is_time = perf.str.match(r"^(\d+d )?\d+:\d{2}:\d{2} h$")
is_dist = perf.str.match(r"^[\d.]+ ?(km|mi)$")
date_year = pd.to_numeric(df["Event dates"].astype(str).str[-4:], errors="coerce")
race_rows = df.groupby(RACE)["Athlete ID"].transform("size")

# a) Duplicated identifiers
add("Duplicated identifiers", "Rows whose key (Athlete ID + Event name + Event dates + Event distance/length) "
    "appears more than once", df.duplicated(KEY, keep=False))
add("Duplicated identifiers", "Rows that are exact copies of another row (all 13 columns)", df.duplicated(keep=False))

# b) Impossible or implausible values
add("Impossible or implausible values", "Age at the event (Year of event - Athlete year of birth) under 10", age < 10)
add("Impossible or implausible values", "Age at the event over 90", age > 90)
add("Impossible or implausible values", "Average speed is 0 or below", speed <= 0)
add("Impossible or implausible values", "Average speed above 20 km/h", speed > 20)
add("Impossible or implausible values", "Performance is a time followed by 'km' (neither a time nor a distance)",
    ~is_time & ~is_dist)
add("Impossible or implausible values", "Performance of zero (0:00:00 h, 0 km or 0:00:00 km)",
    perf.str.match(r"^0+(:00:00)? ?(h|km|mi)$"))
add("Impossible or implausible values", "Race has more rows than its stated 'Event number of finishers'",
    race_rows > df["Event number of finishers"])
add("Impossible or implausible values", "Race has fewer rows than its stated 'Event number of finishers'",
    race_rows < df["Event number of finishers"])

# c) Categories spelled more than one way, and odd codes
# Two spellings count as the same value if they match after: lower case, spaces removed,
# and (for distances) a number ending in "k" read as "km" (so "160k" matches "160km").
# The most common spelling in each group is treated as the main one; the problem rows are
# the rows with any other spelling, and the examples show one row for each of three other spellings.
for col in ["Event distance/length", "Athlete gender", "Athlete age category", "Athlete country"]:
    s = df[col].dropna().astype(str)
    norm = s.str.lower().str.replace(" ", "", regex=False)
    if col == "Event distance/length":
        norm = norm.str.replace(r"(?<=\d)k$", "km", regex=True)
    counts = pd.DataFrame({"norm": norm, "spelling": s}).groupby(["norm", "spelling"]).size().reset_index(name="rows")
    counts = counts.sort_values(["norm", "rows"], ascending=[True, False])
    counts["main"] = counts.groupby("norm")["spelling"].transform("first")
    counts = counts[counts.groupby("norm")["spelling"].transform("size") > 1]
    other = counts[counts["spelling"] != counts["main"]].sort_values("rows", ascending=False)
    mask = df[col].isin(other["spelling"])
    examples = [df.index[df[col] == sp][0] for sp in other["spelling"].head(3)]
    groups = {k: " / ".join(f"{a} ({b:,})" for a, b in zip(g["spelling"], g["rows"]))
              for k, g in counts.groupby("norm")}
    note = (f"{len(groups):,} groups. Each group lists its spellings with row counts, main spelling first "
            f"(largest 15 groups by rows shown): "
            + "; ".join(groups[k] for k in counts.groupby("norm")["rows"].sum().sort_values(ascending=False).index[:15]))
    add("Categories spelled more than one way",
        f"{col}: rows using a less common spelling of the same value", mask, examples, note)
add("Categories spelled more than one way", "Athlete gender is not M or F",
    df["Athlete gender"].notna() & ~df["Athlete gender"].isin(["M", "F"]))
add("Categories spelled more than one way", "Athlete country is not a 3-letter code",
    df["Athlete country"].notna() & ~df["Athlete country"].astype(str).str.fullmatch(r"[A-Z]{3}"))
add("Categories spelled more than one way", "Event distance/length is not one of the publisher's types "
    "(50km, 100km, 50mi, 100mi, 6h, 12h, 24h, 48h, 72h, 6d, 10d)",
    ~df["Event distance/length"].isin(["50km", "100km", "50mi", "100mi", "6h", "12h", "24h", "48h", "72h", "6d", "10d"]))

# d) Dates outside the stated period, or not matching
add("Dates outside the stated period", f"Year of event before {STATED_FIRST} or after {STATED_LAST}",
    (df["Year of event"] < STATED_FIRST) | (df["Year of event"] > STATED_LAST))
add("Dates outside the stated period", "Last four digits of Event dates are not a year",
    date_year.isna())
add("Dates outside the stated period", "Year in Event dates differs from Year of event",
    date_year.notna() & (date_year != df["Year of event"]))
add("Dates outside the stated period", "Athlete year of birth after the Year of event",
    df["Athlete year of birth"] > df["Year of event"])

# e) Columns stored as the wrong type
add("Columns stored as the wrong type", "Athlete average speed is text; values that are not numbers",
    df["Athlete average speed"].notna() & speed.isna())
add("Columns stored as the wrong type", "Athlete year of birth is a decimal number (float); "
    "values with a fraction", df["Athlete year of birth"].notna() & (df["Athlete year of birth"] % 1 != 0))

md += ["## 2. Problems found", "", "Each problem shows its count and three example rows.", ""]
summary = []
for i, (group, name, count, mask, examples, note) in enumerate(problems, 1):
    summary.append({"#": i, "Group": group, "Problem": name, "Rows": f"{count:,}", "Share": f"{count / n:.2%}"})
    print(f"{i}. [{group}] {name}: {count:,} rows ({count / n:.2%})")
    md += [f"### {i}. {name}", "", f"Group: {group}. Rows: {count:,} ({count / n:.2%}).", ""]
    if note:
        print("   " + note)
        md += [note, ""]
    if count:
        ex = df.loc[examples, SHOW] if examples is not None else df.loc[mask, SHOW].head(3)
        print(ex.to_string(), "\n")
        md += table(ex.reset_index().rename(columns={"index": "Row"})) + [""]
    else:
        print("   (none)\n")
        md += ["No rows.", ""]

# f) Columns the data dictionary does not explain (from the saved data cards, not computed)
md += ["### Columns the data dictionary does not explain", "",
       "The publisher (dataset-metadata_aiaiaidavid.json) lists all 13 column names with a storage type, "
       "and explains in words only: Event name (holds the country), Event dates (season can be derived), "
       "Event distance/length (the race types), Athlete ID (one number per runner) and speed (km/h). "
       "Not explained by the publisher: Year of event, Event number of finishers, Athlete performance, "
       "Athlete club, Athlete country, Athlete year of birth, Athlete gender, Athlete age category. "
       "Explanations for those come only from the re-upload by fatihyavuzz (a secondary source). "
       "Neither source explains the gender value X, or that timed races (6h, 24h, ...) record the "
       "distance covered instead of a time.", ""]

md[6:6] = ["## Summary of problems", ""] + table(pd.DataFrame(summary)) + [""]
OUT.write_text("\n".join(md) + "\n", encoding="utf-8")
print(f"Wrote {OUT.relative_to(ROOT)}")
