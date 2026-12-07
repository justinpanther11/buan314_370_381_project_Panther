"""Course Prompt 5.5: tests that guard the processed data.

Checks five things and prints PASS or FAIL beside each test:
  A. the identifier (athlete_id + race_id) is unique;
  B. the row count is 183,544;
  C. every numeric variable lies inside its codebook range;
  D. every categorical variable takes only its codebook values;
  E. the row accounting in the wrangling log adds up.
If any test fails, the script stops with an error that names the failed tests.

Each range or value list below is written next to the exact "Allowed values or range" text in
documentation/codebook.md. Test 0 checks that the codebook still says that text, so the tests
cannot drift away from the codebook without a FAIL.

Missing values are not tested against ranges (a missing value has no value to test); the
codebook reports them separately.

Checks only: reads three files, changes nothing, saves nothing.
"""

import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
CODEBOOK = ROOT / "documentation" / "codebook.md"
LOG = ROOT / "documentation" / "wrangling_log.md"
RAW = ROOT / "data" / "raw" / "TWO_CENTURIES_OF_UM_RACES.csv"

EXPECTED_ROWS = 183_544

df = pd.read_csv(DATA, low_memory=False)
results = []                                    # (test name, passed?, detail)


def test(name, bad_count, detail=""):
    """Record one test: it passes when bad_count is 0."""
    results.append((name, bad_count == 0, detail if detail else f"{bad_count:,} rows break it"))


def whole(s):
    """True where a number has no decimal part."""
    return s == s.round()


# ------------------------------------------------------------ 0. the tests match the codebook
# name: (codebook text, function that returns True for every BAD value among the non-missing ones)
s = df  # short name used inside the rules
NUMERIC = {
    "athlete_id": ("Positive whole number", lambda x: (x <= 0) | ~whole(x)),
    "year": ("1798 to 2022 (publisher's stated period)", lambda x: ~x.between(1798, 2022) | ~whole(x)),
    "distance_mi": ("99 to 101 (100-mile races, step 7)", lambda x: ~x.between(99, 101)),
    "n_finishers_stated": ("Whole number, 1 or more", lambda x: (x < 1) | ~whole(x)),
    "race_size": ("Whole number, 1 or more", lambda x: (x < 1) | ~whole(x)),
    "finish_hours": ("11 or more (no maximum)", lambda x: x < 11),
    "race_pct": ("More than 0, up to 1", lambda x: (x <= 0) | (x > 1)),
    "birth_year": ("Gives an age of 10 to 90 in the race year",
                   lambda x: ~(s.loc[x.index, "year"] - x).between(10, 90) | ~whole(x)),
    "age": ("10 to 90", lambda x: ~x.between(10, 90) | ~whole(x)),
    "prior_ultras": ("Whole number, 0 or more", lambda x: (x < 0) | ~whole(x)),
    "prior_100s": ("Whole number, 0 or more, not more than prior_ultras",
                   lambda x: (x < 0) | ~whole(x) | (x > s.loc[x.index, "prior_ultras"])),
    "avg_past_pct": ("More than 0, up to 1", lambda x: (x <= 0) | (x > 1)),
}
CATEGORICAL = {
    "distance_raw": ("Text", lambda x: ~x.astype(str).str.fullmatch(r"\d+(\.\d+)?(km|mi)")),  # units: 'text with km or mi'
    "race_kind": ("distance (the only kind in this file)", lambda x: ~x.isin(["distance"])),
    "top_half": ("0 = not in top half, 1 = top half", lambda x: ~x.isin([0, 1])),
    "country": ("3 capital letters", lambda x: ~x.astype(str).str.fullmatch(r"[A-Z]{3}")),
    "gender": ("M or F", lambda x: ~x.isin(["M", "F"])),
    "female": ("0 = male (M), 1 = female (F)", lambda x: ~x.isin([0, 1])),
}

codebook_text = {}
for line in CODEBOOK.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 11 and cells[0] not in ("Name", "---"):
        codebook_text[cells[0]] = cells[4]            # column 5 = "Allowed values or range"

wrong = [n for n, (text, _) in {**NUMERIC, **CATEGORICAL}.items() if codebook_text.get(n) != text]
test("0. Every range and value list in this script matches codebook.md", len(wrong),
     "all match" if not wrong else f"differ: {', '.join(wrong)}")

# ------------------------------------------------------------ A. identifier unique
dups = df.duplicated(["athlete_id", "race_id"], keep=False).sum()
test("A. Identifier (athlete_id + race_id) is unique", dups,
     f"{dups:,} rows share an athlete_id + race_id with another row")

# ------------------------------------------------------------ B. row count
test("B. Row count equals 183,544", int(len(df) != EXPECTED_ROWS), f"file has {len(df):,} rows")

# ------------------------------------------------------------ C. numeric ranges
for name, (text, bad) in NUMERIC.items():
    x = df[name].dropna()
    k = int(bad(x).sum())
    test(f"C. {name} inside '{text}'", k,
         f"{k:,} of {len(x):,} non-missing values outside; observed {x.min():g} to {x.max():g}")

# ------------------------------------------------------------ D. categorical values
for name, (text, bad) in CATEGORICAL.items():
    x = df[name].dropna()
    k = int(bad(x).sum())
    shown = ", ".join(map(str, sorted(x[bad(x)].astype(str).unique())[:5]))
    test(f"D. {name} only '{text}'", k,
         f"{k:,} of {len(x):,} non-missing values not allowed" + (f" (e.g. {shown})" if k else ""))

# ------------------------------------------------------------ E. wrangling log accounting
rows = []
for line in LOG.read_text(encoding="utf-8").splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 6 and cells[0].isdigit():
        rows.append({"step": int(cells[0]), "what": cells[1],
                     "before": int(cells[3].replace(",", "")), "after": int(cells[4].replace(",", ""))})
log = pd.DataFrame(rows)

# E1. each step starts where the one before it ended
breaks = [f"step {a} ends {x:,} but step {b} starts {y:,}"
          for a, x, b, y in zip(log["step"], log["after"], log["step"][1:], log["before"][1:]) if x != y]
test("E1. Each step's 'rows before' equals the previous step's 'rows after'", len(breaks),
     "all linked" if not breaks else "; ".join(breaks))

# E2. the first step starts at the raw file's row count (counted from the raw file itself)
n_raw = len(pd.read_csv(RAW, usecols=["Athlete ID"], low_memory=False))
first = log["before"].iloc[0]
test("E2. First step starts at the raw file's row count", int(first != n_raw),
     f"log starts at {first:,}; raw file has {n_raw:,} rows")

# E3. the last step ends at the processed file's row count
last = log["after"].iloc[-1]
test("E3. Last step ends at the processed file's row count", int(last != len(df)),
     f"log ends at {last:,}; processed file has {len(df):,} rows")

# E4. the rows removed step by step add up to raw minus processed
removed = log["before"] - log["after"]
by_step = ", ".join(f"step {st}: {r:,}" for st, r in zip(log["step"], removed) if r)
test("E4. Rows removed, summed over steps, equal raw rows minus processed rows",
     int(removed.sum() != n_raw - len(df)),
     f"{by_step}; total {removed.sum():,} vs {n_raw:,} - {len(df):,} = {n_raw - len(df):,}")

# E5. the counts written in the 'What changed' text agree with the row columns
claims = []
for st, pattern in [(15, r"Dropped ([\d,]+)"), (28, r"Removed ([\d,]+)")]:
    r = log[log["step"] == st].iloc[0]
    said = int(re.search(pattern, r["what"]).group(1).replace(",", ""))
    if said != r["before"] - r["after"]:
        claims.append(f"step {st} says {said:,}, columns give {r['before'] - r['after']:,}")
r27 = log[log["step"] == 27].iloc[0]
kept, minus = (int(v.replace(",", "")) for v in re.search(r"\(([\d,]+)\) minus the ([\d,]+)", r27["what"]).groups())
if kept - minus != r27["after"]:
    claims.append(f"step 27 says {kept:,} - {minus:,} = {kept - minus:,}, but rows after is {r27['after']:,}")
test("E5. Counts in the 'What changed' text match the row columns (steps 15, 28, 27)", len(claims),
     "all agree" if not claims else "; ".join(claims))

# ------------------------------------------------------------ report
print(f"Validation of {DATA.relative_to(ROOT)} ({len(df):,} rows, {df.shape[1]} columns)\n")
for name, ok, detail in results:
    print(f"  {'PASS' if ok else 'FAIL'}  {name}\n          {detail}")
failed = [name for name, ok, _ in results if not ok]
print(f"\n{len(results) - len(failed)} of {len(results)} tests passed.")
if failed:
    sys.exit("STOPPED: these tests failed:\n  " + "\n  ".join(failed))
print("All tests passed.")
