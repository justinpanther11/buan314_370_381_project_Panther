"""Viewer (helper, not a numbered step): look at the processed data's columns and every table in
output/tables without scrolling the terminal.

Two ways to use it:
1. Run it once. It writes output/all_tables.txt: the columns of the processed data, then every
   table in output/tables, one after another. Open that file in any editor and scroll or search
   (Ctrl+F) as long as you like. Rerun it after new tables are made.
2. In an editor that runs "cells" (VS Code, Spyder), each block starting with "# %%" can be run
   on its own, and the tables can be opened in the editor's data viewer.

Read only: changes no data and no tables. Writes only output/all_tables.txt.
"""

# %% Setup: where the files are
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "hundred_mile_finishes.csv"
TABLES = ROOT / "output" / "tables"
REPORT = ROOT / "output" / "all_tables.txt"

pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 40)
pd.set_option("display.max_rows", 300)
pd.set_option("display.max_colwidth", 60)

# %% The processed data: every column, its type, how many values are filled in, and 3 example rows
df = pd.read_csv(DATA, low_memory=False)
columns = pd.DataFrame({"Column": df.columns,
                        "Type": df.dtypes.astype(str).values,
                        "Rows with a value": df.notna().sum().values,
                        "Rows missing": df.isna().sum().values,
                        "Example": df.iloc[0].astype(str).values})
print(f"Processed data: {len(df):,} rows, {df.shape[1]} columns\n")
print(columns.to_string(index=False))

# %% Every table in output/tables, in name order (q01a, q01b, ..., q12b, then the checks)
tables = {p.stem: pd.read_csv(p) for p in sorted(TABLES.glob("*.csv"))}
for name, t in tables.items():
    print(f"\n=== {name}")
    print(t.to_string(index=False))

# %% Write everything above into one text file you can open and search
with open(REPORT, "w", encoding="utf-8") as f:
    f.write(f"Processed data: {len(df):,} rows, {df.shape[1]} columns\n\n")
    f.write(columns.to_string(index=False) + "\n")
    for name, t in tables.items():
        f.write(f"\n\n=== {name}  (output/tables/{name}.csv)\n")
        f.write(t.to_string(index=False) + "\n")
print(f"\nWrote {REPORT.relative_to(ROOT)} ({len(tables)} tables)")
