"""Step 1 (course Prompt 4.1): download the raw data and its data dictionary into data/raw,
then write documentation/data_provenance.md.

Dataset: "The big dataset of ultra-marathon running", Kaggle user aiaiaidavid.
This script never edits a raw file. A file already in data/raw is never overwritten:
the data file is checked by checksum, and the dictionary files are kept as first saved.
No passwords or keys: both Kaggle addresses used here are public and need no sign-in.
"""

import hashlib
import json
import re
import shutil
import urllib.request
from datetime import datetime
from pathlib import Path

import kagglehub
import pandas as pd

HANDLE = "aiaiaidavid/the-big-dataset-of-ultra-marathon-running"
LANDING_PAGE = "https://www.kaggle.com/datasets/aiaiaidavid/the-big-dataset-of-ultra-marathon-running"
FILE_ADDRESS = "https://www.kaggle.com/api/v1/datasets/download/aiaiaidavid/the-big-dataset-of-ultra-marathon-running"
DICTIONARIES = {   # saved name in data/raw : public address of the data card (JSON)
    "dataset-metadata_aiaiaidavid.json":
        "https://www.kaggle.com/api/v1/datasets/metadata/aiaiaidavid/the-big-dataset-of-ultra-marathon-running",
    "dataset-metadata_fatihyavuzz.json":
        "https://www.kaggle.com/api/v1/datasets/metadata/fatihyavuzz/two-centuries-of-um-races",
}
DATA_FILE = "TWO_CENTURIES_OF_UM_RACES.csv"

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
PROVENANCE = ROOT / "documentation" / "data_provenance.md"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def when(path):
    """Date and time the file was saved (its 'Date modified'), local time."""
    return datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")


RAW_DIR.mkdir(parents=True, exist_ok=True)
run_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# --- 1. Data files: kagglehub downloads (or reuses its cache); copy only if missing or different ---
cache_dir = Path(kagglehub.dataset_download(HANDLE))
version = re.search(r"versions[\\/](\d+)", str(cache_dir))
version = version.group(1) if version else "not shown"
print(f"Kaggle cache folder: {cache_dir}  (dataset version {version})\n")
files = []
for src in sorted(p for p in cache_dir.rglob("*") if p.is_file()):
    dest = RAW_DIR / src.name
    src_hash = sha256(src)
    if dest.exists() and sha256(dest) == src_hash:
        status = "already present with the same checksum; not downloaded again"
    else:
        shutil.copy2(src, dest)
        assert sha256(dest) == src_hash, f"Copy of {src.name} does not match the download!"
        status = "copied; checksum verified"
    files.append((dest, src_hash, status))
    print(f"{dest.name}: {dest.stat().st_size:,} bytes; {status}")

# --- 2. Data dictionaries: save once; never overwrite ---
for name, url in DICTIONARIES.items():
    dest = RAW_DIR / name
    if dest.exists():
        status = "already present; kept as first saved (not downloaded again)"
    else:
        with urllib.request.urlopen(url) as r:
            dest.write_bytes(r.read())
        status = "downloaded"
    files.append((dest, sha256(dest), status))
    print(f"{name}: {dest.stat().st_size:,} bytes; {status}")

# --- 3. Rows and columns of the data file, and the count stated by the publisher ---
df = pd.read_csv(RAW_DIR / DATA_FILE, low_memory=False)
card = json.loads((RAW_DIR / "dataset-metadata_aiaiaidavid.json").read_text(encoding="utf-8"))["info"]
stated = re.search(r"contains\W*([\d,]+)\s+ultra-marathon race records", card.get("descriptionNullable", ""))
stated_rows = int(stated.group(1).replace(",", "")) if stated else None
licenses = ", ".join(l.get("nameNullable") or l.get("name", "") for l in card.get("licenses", [])) or "not stated"

print(f"\nRow count: stated on the publisher's page {stated_rows:,}; in {DATA_FILE} {len(df):,} "
      f"(difference {stated_rows - len(df):+,}); columns {df.shape[1]}")
print("\nFirst five rows of the data file:")
print(df.head(5).to_string())

# --- 4. Write documentation/data_provenance.md ---
# The download facts table is rebuilt each run. The hand-written section (Prompt 4.2),
# which starts at HAND_WRITTEN, is read first and put back unchanged after the table.
HAND_WRITTEN = "## Publisher's description and limits (Prompt 4.2)"
old_text = PROVENANCE.read_text(encoding="utf-8") if PROVENANCE.exists() else ""
kept = old_text[old_text.index(HAND_WRITTEN):] if HAND_WRITTEN in old_text else ""
rows = [
    ("Data set", card.get("titleNullable", "not stated"), "Publisher's data card (dataset-metadata_aiaiaidavid.json)"),
    ("Publisher", f"Kaggle user {card.get('ownerUserNullable', 'not stated')} (David); original collector not named", "Data card: data obtained from public websites"),
    ("Landing page", LANDING_PAGE, "Opened November 30, 2026"),
    ("File address", FILE_ADDRESS, "Kaggle's public download address used by kagglehub"),
    ("Data dictionary addresses", "; ".join(DICTIONARIES.values()), "Kaggle public metadata (data card) for the publisher's page and a re-upload with column explanations"),
    ("Version", f"Kaggle dataset version {version}", "From the kagglehub cache folder name"),
    ("License", licenses, "Data card"),
    ("How obtained", "Scripted download: scripts/01_download.py (kagglehub, no sign-in)", "This script"),
    ("Script last run", run_time, "Local time on my computer"),
]
for path, digest, status in files:
    detail = f"{path.stat().st_size:,} bytes; SHA-256 {digest}; saved {when(path)}; {status}"
    rows.append((f"File: {path.name}", detail, "Computed by this script"))
rows.append((f"Rows and columns of {DATA_FILE}", f"{len(df):,} rows; {df.shape[1]} columns",
             f"Publisher's page states {stated_rows:,} records (difference {stated_rows - len(df):+,})"))

lines = ["# Data provenance", "",
         "The download facts table is written by scripts/01_download.py; rerun the script instead of "
         "editing it. The section \"Publisher's description and limits\" further down is written by hand "
         "(Prompt 4.2), and the script keeps it when it rewrites the table.", "",
         "| Field | Detail | Evidence or how verified |", "|---|---|---|"]
lines += [f"| {a} | {b} | {c} |" for a, b, c in rows]
PROVENANCE.write_text("\n".join(lines) + "\n" + ("\n" + kept if kept else ""), encoding="utf-8")
print(f"\nWrote {PROVENANCE.relative_to(ROOT)}")
