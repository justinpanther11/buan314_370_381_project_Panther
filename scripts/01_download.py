"""Step 1: download the raw data from Kaggle and save it, unchanged, in Data/Raw.

Dataset: "The Big Dataset of Ultra-Marathon Running"
Kaggle handle: aiaiaidavid/the-big-dataset-of-ultra-marathon-running
This script never edits the data. It only copies the downloaded files byte for byte.
"""

import hashlib
import shutil
from datetime import datetime, timezone
from pathlib import Path

import kagglehub

HANDLE = "aiaiaidavid/the-big-dataset-of-ultra-marathon-running"
RAW_DIR = Path(__file__).resolve().parent.parent / "data" / "raw"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


cache_dir = Path(kagglehub.dataset_download(HANDLE))
print(f"Downloaded at (UTC): {datetime.now(timezone.utc):%Y-%m-%d %H:%M:%S}")
print(f"Kaggle cache folder: {cache_dir}\n")

RAW_DIR.mkdir(parents=True, exist_ok=True)

for src in sorted(p for p in cache_dir.rglob("*") if p.is_file()):
    dest = RAW_DIR / src.name
    src_hash = sha256(src)
    if dest.exists() and sha256(dest) == src_hash:
        status = "already present, identical - not copied again"
    else:
        shutil.copy2(src, dest)
        assert sha256(dest) == src_hash, f"Copy of {src.name} does not match the download!"
        status = "copied, checksum verified"
    print(f"{src.name}")
    print(f"  size:    {src.stat().st_size:,} bytes ({src.stat().st_size / 1024**2:,.1f} MB)")
    print(f"  SHA-256: {src_hash}")
    print(f"  status:  {status}\n")
