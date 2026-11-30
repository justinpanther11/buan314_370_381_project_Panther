"""Step 2f: course Prompt 2.2, inspect the downloaded file. READ ONLY.

Nothing is cleaned, renamed, filtered or saved. The raw files are only read.
Column meanings are quoted from the data dictionaries on the two Kaggle pages,
or marked "undocumented".
"""

import csv
from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES.csv"
OTHER_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES"   # the extensionless file
STATED_ROWS = 7_461_226   # "The dataset contains 7,461,226 ultra-marathon race records" (Kaggle page)

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 250)

# =====================================================================
# PART 1. Why 7,461,195 rows and not 7,461,226? Look at the raw text.
# =====================================================================


def raw_line_check(path):
    """Read a file line by line as plain text and as CSV; count what we find."""
    with open(path, "rb") as f:                       # raw bytes, no interpretation
        physical_lines = sum(1 for _ in f)
    blank = 0
    records = 0
    wrong_width = 0
    multi_line = 0
    examples = []
    with open(path, encoding="utf-8", newline="", errors="replace") as f:
        reader = csv.reader(f)
        header = next(reader)
        last_line = reader.line_num
        for row in reader:
            span = reader.line_num - last_line          # how many text lines this record used
            last_line = reader.line_num
            if not row:
                blank += 1
                continue
            records += 1
            if span > 1:
                multi_line += 1
            if len(row) != len(header):
                wrong_width += 1
                if len(examples) < 3:
                    examples.append((reader.line_num, len(row), row[:4]))
    print(f"\n{path.name}")
    print(f"  text lines (including header):   {physical_lines:,}")
    print(f"  header columns:                  {len(header)}")
    print(f"  data records read as CSV:        {records:,}")
    print(f"  blank lines:                     {blank:,}")
    print(f"  records spread over 2+ lines:    {multi_line:,}")
    print(f"  records with not {len(header)} fields:   {wrong_width:,}")
    for line_no, width, start in examples:
        print(f"    e.g. ending at line {line_no:,}: {width} fields, starts {start}")
    return records


print("PART 1. RAW TEXT CHECK (this reads each file once; may take a few minutes)")
csv_records = raw_line_check(CSV_FILE)
other_records = raw_line_check(OTHER_FILE)

# =====================================================================
# PART 2. Load with pandas (same as before) and describe the columns.
# =====================================================================
print("\n\nPART 2. LOAD WITH PANDAS")
df = pd.read_csv(CSV_FILE, low_memory=False)
print(f"\nRow count check:")
print(f"  stated on the Kaggle page:        {STATED_ROWS:,}")
print(f"  .csv loaded by pandas:            {len(df):,}   (difference {STATED_ROWS - len(df):+,})")
print(f"  .csv records read by csv module:  {csv_records:,}")
print(f"  extensionless file records:       {other_records:,}")
print(f"Columns: {df.shape[1]}")

numeric_cols = df.select_dtypes(include="number").columns.tolist()
categorical_cols = [c for c in df.columns if c not in numeric_cols]
summary = pd.DataFrame({
    "type": df.dtypes.astype(str),
    "missing %": (df.isna().mean() * 100).round(2),
    "distinct values": df.nunique(dropna=True),
})
print("\nColumns (name, type, share missing, distinct values):")
print(summary.to_string())
print(f"\nNumeric columns ({len(numeric_cols)}): {numeric_cols}")
print(f"Categorical (text) columns ({len(categorical_cols)}): {categorical_cols}")
two_cat = [c for c in categorical_cols if df[c].nunique(dropna=True) == 2]
print(f"Categorical columns with exactly two categories: {two_cat if two_cat else 'none'}")
print("Athlete gender values (to see if it reduces to two):")
print(df["Athlete gender"].value_counts(dropna=False).to_string())

# =====================================================================
# PART 3. Earliest and latest date.
# =====================================================================
print("\n\nPART 3. DATES")
print(f"Year of event: earliest {df['Year of event'].min()}, latest {df['Year of event'].max()}")
# Event dates can be one day ("06.01.2018") or a range ("05.-06.01.2018").
# Take the LAST full date in the text (the end day) for this check only.
end = df["Event dates"].str.extract(r"(\d{2})\.(\d{2})\.(\d{4})\s*$")
end_date = pd.to_datetime(end[2] + "-" + end[1] + "-" + end[0], format="%Y-%m-%d", errors="coerce")
print(f"Event dates readable as a full date: {end_date.notna().sum():,}; "
      f"not readable (e.g. day or month written 00): {end_date.isna().sum():,}")
print(f"Earliest full event date: {end_date.min().date()}   Latest: {end_date.max().date()}")

# =====================================================================
# PART 4. Five example rows (the first five in the file; nothing random).
# =====================================================================
print("\n\nPART 4. FIRST FIVE ROWS OF THE FILE")
print(df.head(5).to_string())

# =====================================================================
# PART 5. What is one row, and is the identifier unique?
# =====================================================================
print("\n\nPART 5. UNIQUENESS OF THE ROW IDENTIFIER")
key3 = ["Athlete ID", "Event name", "Event dates"]
key4 = key3 + ["Event distance/length"]
for key in [key3, key4]:
    extra = df.duplicated(subset=key).sum()            # rows that repeat an earlier key
    involved = df.duplicated(subset=key, keep=False).sum()
    print(f"Key {key}:")
    print(f"  duplicated identifiers (extra rows): {extra:,}   rows involved: {involved:,}")
print(f"Rows that are exact copies of another row (all 13 columns): {df.duplicated().sum():,}")

# =====================================================================
# PART 6. Map every variable my statements need to a column.
# =====================================================================
print("\n\nPART 6. VARIABLE MAP")
dictionary = {   # quotes from the Kaggle data cards (fatihyavuzz page unless noted)
    "Athlete performance": "The recorded completion time of each athlete, showing hours, minutes, and seconds",
    "Athlete ID": "A unique identifier assigned to each athlete in the dataset",
    "Event name": "The name of the marathon or running event, often including the location and country abbreviation",
    "Event dates": "The exact date of the event in day, month, and year format",
    "Event distance/length": "The length of the race course, usually measured in kilometers",
    "Athlete year of birth": "The athlete's birth year, which helps to estimate the athlete's age during the event",
    "Year of event": "The year when the marathon event took place",
    "Athlete gender": "The athlete's gender, represented by \"M\" for male and \"F\" for female",
    "Event number of finishers": "The total number of participants who successfully finished the event",
}
needs = [
    ("Finish time (hours)", "Athlete performance", "convert text like '27:44:10 h' to hours"),
    ("Top half of race (yes/no)", None, "absent; can be built by ranking Athlete performance within Event name + Event dates"),
    ("Age at race", None, "absent; can be built as Year of event minus Athlete year of birth"),
    ("Average past placing", None, "absent; can be built from earlier rows with the same Athlete ID"),
    ("# of prior ultras", None, "absent; can be built from earlier rows with the same Athlete ID"),
    ("Past 100-mile finish times", None, "absent; can be built from earlier 100-mile rows with the same Athlete ID"),
    ("Athlete ID (key)", "Athlete ID", ""),
    ("Event name (key)", "Event name", ""),
    ("Event dates (key)", "Event dates", ""),
    ("100-mile scope (99-101 mi)", "Event distance/length", "convert km/mi text to miles"),
    ("Year range 1870-2022", "Year of event", ""),
    ("Gender (extra driver)", "Athlete gender", ""),
    ("Race size (extra driver)", "Event number of finishers", ""),
    ("5 ultras per year limit", None, "absent; can be counted per Athlete ID per Year of event"),
]
for need, col, note in needs:
    if col:
        meaning = dictionary.get(col, "undocumented")
        print(f"- {need}: column '{col}' -- \"{meaning}\"" + (f"  [{note}]" if note else ""))
    else:
        print(f"- {need}: {note}")
