"""Step 14 (course Prompt 5.4): write documentation/codebook.md, one row per variable in the
processed file data/processed/hundred_mile_finishes.csv.

Read only: changes no data. Labels and definitions are written by hand below; every number
(type, share missing, observed range or values) is computed from the processed file.

Definition sources:
- "Publisher": the About Dataset text of the publisher's data card, data/raw/dataset-metadata_aiaiaidavid.json.
- Where the publisher is silent, the label is UNDOCUMENTED and left for Justin. The notes then quote the
  re-upload by fatihyavuzz (data/raw/dataset-metadata_fatihyavuzz.json), a secondary source with another license.
- Variables we created: defined by our own cleaning plan (documentation/cleaning_plan.md, step number given),
  not by the publisher.
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
OUT = ROOT / "documentation" / "codebook.md"

PUB = "Publisher, About Dataset (data/raw/dataset-metadata_aiaiaidavid.json)"
SEC = "Secondary source (fatihyavuzz re-upload) says: "
PLAN = "Our cleaning plan, step "
U = "UNDOCUMENTED (label left for Justin)"

# name: (label, definition source, units, allowed values or range, check, raw columns, how transformed, notes)
# check = function that returns True for values OUTSIDE the stated range (missing values are not checked)
whole = lambda s: s % 1 != 0
V = {
    "athlete_id": ("A numerical ID representing each unique runner (publisher's words)", PUB, "none (an ID)",
                   "Positive whole number", lambda s: (s < 1) | whole(s), "Athlete ID", "Renamed (step 1)",
                   "Our check: one ID can cover more than one person (prompt log Entry 20); IDs shared within one race were left out (step 16 D)."),
    "race_id": ("One race: event name + event dates + standardized distance", PLAN + "18", "none (an ID)",
                "Text 'name / dates / distance'", None, "Event name; Event dates; Event distance/length",
                "Joined with ' | ' (step 18)", "With athlete_id, identifies one row."),
    "year": ("UNDOCUMENTED by the publisher. Justin's label: the year of the race", "Publisher lists the name and type only (int64); the data card says records run 1798 to 2022",
             "calendar year", "1798 to 2022 (publisher's stated period)", lambda s: (s < 1798) | (s > 2022) | whole(s),
             "Year of event", "Renamed (step 1); used as the race year, also for dates across New Year (step 19)",
             SEC + "'The year when the marathon event took place.'"),
    "event_dates": ("Event dates; seasonal information can be found here beyond the year (publisher's words)", PUB,
                    "day.month.year text", "Text ending in a 4-digit year", None, "Event dates", "Renamed (step 1); kept as text",
                    SEC + "'The exact date of the event in day, month, and year format.' Multi-day races give a range, e.g. 24.-25.03.2018."),
    "event_name": ("Event name; includes the country location (publisher's words)", PUB, "none (text)", "Text",
                   None, "Event name", "Renamed (step 1)", "The country appears in brackets at the end, e.g. (USA)."),
    "distance_raw": ("Type of race: a distance (50km, 100km, 50mi, 100mi) or a length in time (6h ... 10d) (publisher's words)",
                     PUB, "text with km or mi", "Text", None, "Event distance/length",
                     "Renamed (step 1); spelling standardized: trimmed, lower case, 'k' read as 'km' (step 5)",
                     "Called 'raw' because it is the text form; the number is distance_mi."),
    "distance_mi": ("Race distance in miles", PLAN + "6", "miles", "99 to 101 (100-mile races, step 7)",
                    lambda s: (s < 99) | (s > 101), "Event distance/length", "Number in the text; km x 0.621371 (step 6)", ""),
    "race_kind": ("Kind of race: distance, timed or other (stage races)", PLAN + "6", "none (category)",
                  "distance (the only kind in this file)", lambda s: s != "distance", "Event distance/length",
                  "From the distance text (step 6)", "Timed and stage races are in the full data and in runners' histories, not in this file. Split rows (times "
                  "taken partway through a longer timed race) were removed from all rows (step 28)."),
    "n_finishers_stated": ("UNDOCUMENTED by the publisher. Justin's label: the number of finishers the race stated", "Publisher lists the name and type only (int64)", "people", "Whole number, 1 or more",
                           lambda s: (s < 1) | whole(s), "Event number of finishers", "Renamed (step 1); not changed",
                           SEC + "'The total number of participants who successfully finished the event.'"),
    "race_size": ("Number of rows (finishers) in the race in the full data", PLAN + "17", "people",
                  "Whole number, 1 or more", lambda s: (s < 1) | whole(s), "Event name; Event dates; Event distance/length",
                  "Rows counted per race_id in all rows after step 15 (step 17)", "Can differ from n_finishers_stated."),
    "performance_raw": ("UNDOCUMENTED by the publisher. Justin's label: the time it took the athlete to finish the race", "Publisher lists the name and type only (object)", "text 'h:mm:ss h' or 'Nd h:mm:ss h'",
                        "Text time", None, "Athlete performance",
                        "Renamed (step 1); values written as a time + 'km' set to missing (step 10)",
                        SEC + "'The recorded completion time of each athlete, showing hours, minutes, and seconds.'"),
    "finish_hours": ("Finish time in hours (numeric target)", PLAN + "8", "hours", "11 or more (no maximum)",
                     lambda s: s < 11, "Athlete performance", "Days x 24 + hours + minutes/60 + seconds/3600 (step 8); zero times set to missing (step 9); "
                     "times under 11 hours set to missing (step 29)",
                     "Minimum chosen by Justin: about the fastest 100 miles ever run. No maximum: after the split rows were "
                     "removed (step 28) the slowest times come from real, hard races (prompt log Entries 50-54)."),
    "race_pct": ("Place in the race as a share of finishers by finish time (small = faster)", PLAN + "23",
                 "share (0 to 1)", "More than 0, up to 1", lambda s: (s <= 0) | (s > 1), "Athlete performance; race_id",
                 "Rank of finish_hours within race_id divided by the number of ranked finishers in that race; ties get their average rank (step 23)",
                 "The fastest runner gets 1/(ranked finishers), not exactly 0; the slowest gets 1. Missing where finish_hours is missing (step 29)."),
    "top_half": ("Finished in the top half of the race: 1 = yes, 0 = no (yes/no target)", PLAN + "25", "none (yes/no)",
                 "0 = not in top half, 1 = top half", lambda s: ~s.isin([0, 1]), "race_pct", "1 if race_pct is 0.5 or less, else 0 (step 25)",
                 "Missing where race_pct is missing."),
    "country": ("UNDOCUMENTED by the publisher. Justin's label: the athletes nationality", "Publisher lists the name and type only (object)", "none (code)", "3 capital letters",
                lambda s: ~s.astype(str).str.fullmatch(r"[A-Z]{3}"), "Athlete country",
                "Renamed (step 1); lower-case codes upper-cased (step 11)",
                SEC + "'The country code representing the athlete's nationality.'"),
    "gender": ("UNDOCUMENTED by the publisher. Justin's label: Male or female", "Publisher says only that the data hold 'information of age, gender'", "none (category)",
               "M or F", lambda s: ~s.isin(["M", "F"]), "Athlete gender", "Renamed (step 1); 'X' set to missing (step 12)",
               SEC + "'represented by \"M\" for male and \"F\" for female.' Neither source explains X."),
    "female": ("1 = female (F), 0 = male (M)", PLAN + "26", "none (yes/no)", "0 = male (M), 1 = female (F)", lambda s: ~s.isin([0, 1]),
               "Athlete gender", "F = 1, M = 0, otherwise missing (step 26)", ""),
    "birth_year": ("UNDOCUMENTED by the publisher. Justin's label: the athlete's birth year", "Publisher lists the name and type only (float64)", "calendar year",
                   "Gives an age of 10 to 90 in the race year", None, "Athlete year of birth",
                   "Renamed (step 1); impossible values (age under 10 or over 90) set to missing (step 14); "
                   "missing values copied from the same Athlete ID's other rows when they agree on one value (step 13)",
                   SEC + "'The athlete's birth year, which helps to estimate the athlete's age during the event.'"),
    "age": ("Age in the race year: year minus birth year", PLAN + "20", "years", "10 to 90",
            lambda s: (s < 10) | (s > 90), "Year of event; Athlete year of birth", "year - birth_year (step 20)",
            "Age at the end of the race year; the exact birthday is not in the data."),
    "prior_ultras": ("Number of ultras the runner finished in earlier calendar years, any distance", PLAN + "21",
                     "races", "Whole number, 0 or more", lambda s: (s < 0) | whole(s), "Athlete ID; Year of event",
                     "Counted from all rows after step 15, earlier calendar years only (step 21)",
                     "Races earlier in the same year are not counted."),
    "prior_100s": ("Number of 100-mile races the runner finished in earlier calendar years", PLAN + "22", "races",
                   "Whole number, 0 or more, not more than prior_ultras", lambda s: (s < 0) | whole(s),
                   "Athlete ID; Year of event; Event distance/length", "Same rule as prior_ultras, 100-mile rows only (step 22)", ""),
    "avg_past_pct": ("Average race_pct over the runner's ranked races in earlier calendar years", PLAN + "24",
                     "share (0 to 1)", "More than 0, up to 1", lambda s: (s <= 0) | (s > 1),
                     "Athlete performance; race_id; Athlete ID; Year of event",
                     "Mean of race_pct in earlier calendar years, distance races only; rounded to 10 decimal places (step 24)",
                     "Missing when the runner has no earlier ranked race; not imputed. Rounding added 2026-12-06 (Justin's approval): without it, 3 rows read 1.0000000000000002, a computer rounding error from adding and subtracting decimals."),
}

df = pd.read_csv(DATA, low_memory=False)
n = len(df)

# extra checks that involve two columns
extra = {
    "birth_year": ((df["year"] - df["birth_year"] < 10) | (df["year"] - df["birth_year"] > 90)) & df["birth_year"].notna(),
    "prior_100s": (df["prior_100s"] > df["prior_ultras"]),
}

missing_from_codebook = [c for c in df.columns if c not in V]
if missing_from_codebook:
    sys.exit(f"STOPPED: columns in the file with no codebook entry: {missing_from_codebook}")


# Type is set by hand, so a category is never described as an amount (course "Gotcha" for Prompt 5.4).
TYPE = {"athlete_id": "Identifier", "race_id": "Identifier", "year": "Whole number", "event_dates": "Text",
        "event_name": "Text", "distance_raw": "Category", "distance_mi": "Decimal number", "race_kind": "Category",
        "n_finishers_stated": "Whole number", "race_size": "Whole number", "performance_raw": "Text",
        "finish_hours": "Decimal number", "race_pct": "Decimal number", "top_half": "Category (yes/no)",
        "country": "Category", "gender": "Category", "female": "Category (yes/no)", "birth_year": "Whole number",
        "age": "Whole number", "prior_ultras": "Whole number", "prior_100s": "Whole number",
        "avg_past_pct": "Decimal number"}
assert set(TYPE) == set(V)


rows, outside = [], []
for col in df.columns:
    label, source, units, allowed, check, raw, how, notes = V[col]
    s = df[col]
    miss = s.isna().sum()
    if pd.api.types.is_numeric_dtype(s) and s.nunique() > 2:
        if TYPE[col] in ("Whole number", "Identifier"):
            observed = f"{int(s.min())} to {int(s.max())} (median {s.median():g})"
        else:
            observed = f"{s.min():.6g} to {s.max():.6g} (median {s.median():.6g})"
    else:
        vc = s.value_counts()
        observed = (f"{len(vc):,} distinct; most common: " if len(vc) > 5 else "") + \
                   "; ".join(f"{k} ({v:,})" for k, v in vc.head(5).items())
    bad = pd.Series(False, index=df.index)
    if check is not None:
        bad = check(s.dropna()).reindex(df.index, fill_value=False)
    if col in extra:
        bad = bad | extra[col]
    if bad.sum():
        outside.append(f"{col}: {bad.sum():,} rows outside '{allowed}'; examples: "
                       + ", ".join(str(v) for v in s[bad].head(3)))
    rows.append([col, label, TYPE[col], units, allowed, observed, f"{miss / n:.2%} ({miss:,} of {n:,})",
                 raw, how, notes, source])

cols = ["Name", "Label", "Type", "Units", "Allowed values or range", "Observed (from the file)", "Missing",
        "From (raw column)", "Transformation", "Notes", "Definition source"]
lines = ["# Codebook", "",
         f"Written by scripts/14_codebook.py (course Prompt 5.4) from data/processed/{DATA.name}: {n:,} rows, "
         f"{df.shape[1]} columns. Rerun the script instead of editing. Observed values and missing shares are computed "
         "from the file. UNDOCUMENTED means the publisher's data card does not define the column; its label is left "
         "for Justin, and the notes quote a secondary source. Step numbers refer to documentation/cleaning_plan.md "
         "and documentation/wrangling_log.md.", "",
         "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
lines += ["| " + " | ".join(str(x).replace("|", "/") for x in r) + " |" for r in rows]
lines += ["", "## Checks", "",
          f"- Rows in this codebook: {len(rows)}; columns in the processed file: {df.shape[1]}; "
          f"{'MATCH' if len(rows) == df.shape[1] else 'DO NOT MATCH'}.",
          "- Variables with observed values outside their stated range: "
          + ("none." if not outside else "")]
lines += [f"  - {o}" for o in outside]
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")

print(f"Codebook rows: {len(rows)}; columns in the processed file: {df.shape[1]}; "
      f"{'MATCH' if len(rows) == df.shape[1] else 'DO NOT MATCH'}")
print("Variables outside their stated range:", "none" if not outside else "")
for o in outside:
    print("  - " + o)
print("UNDOCUMENTED labels still left for Justin:", ", ".join(c for c in df.columns if V[c][0] == U) or "none")
print(f"Wrote {OUT.relative_to(ROOT)}")
