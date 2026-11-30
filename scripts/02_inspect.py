"""Step 2a: inspect the raw data. READ ONLY.

Reports: the first lines of each raw file as plain text, then for the .csv:
dimensions, column names and types, missing values per column, and example rows.
Nothing is cleaned, filtered, sampled, renamed or saved.
"""

from pathlib import Path

import pandas as pd

RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"
CSV_FILE = RAW_DIR / "TWO_CENTURIES_OF_UM_RACES.csv"

pd.set_option("display.max_columns", None)
pd.set_option("display.width", 250)

# Part A: peek at the first 3 lines of every raw file, as plain text
print("=== Part A: first 3 lines of each raw file (plain text) ===")
for f in sorted(RAW_DIR.iterdir()):
    print(f"\n--- {f.name} ---")
    with open(f, "r", encoding="utf-8", errors="replace") as fh:
        for _ in range(3):
            print(fh.readline().rstrip("\n"))

# Part B: load the whole .csv into memory (the file itself is not changed)
print("\n=== Part B: the .csv file ===")
print("Loading... (this may take a minute)")
df = pd.read_csv(CSV_FILE, low_memory=False)

print(f"\nDimensions: {df.shape[0]:,} rows x {df.shape[1]} columns")

print("\nColumn names, types and missing values:")
summary = pd.DataFrame({
    "type": df.dtypes.astype(str),
    "missing": df.isna().sum(),
    "missing_%": (df.isna().mean() * 100).round(2),
})
print(summary.to_string())

print("\nFirst 5 rows:")
print(df.head(5).to_string())

print("\nLast 5 rows:")
print(df.tail(5).to_string())
