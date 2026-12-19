"""Master script (course Prompt 9.1): rebuild the whole project from the raw data in one step.

Runs every numbered script in scripts/ in order (01 to 28), each in a fresh Python session,
plus the two helpers that write files used later: project_style.py (the color file for the
HTML report and the style sample) just before the figures, and view_tables.py at the end.
After each step it reports how long it took and every file it wrote or changed in data/,
output/ and documentation/. It stops at the first step that fails.

Step 01 downloads the raw data from Kaggle (about 830 MB, no sign-in) unless the same file
is already in data/raw; nothing in data/raw is ever changed.

Run from the project folder:  py run_all.py   (Mac/Linux: python3 run_all.py)
The full report is also saved in output/run_all_report.txt.
"""
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPTS = ROOT / "scripts"
WATCHED = [ROOT / "data", ROOT / "output", ROOT / "documentation"]   # where the scripts write
REPORT = ROOT / "output" / "run_all_report.txt"

# the run order: numbered scripts in number order, project_style.py just before 23_figures.py
numbered = sorted(p for p in SCRIPTS.glob("[0-9][0-9]_*.py"))
order = []
for p in numbered:
    if p.name.startswith("23_"):
        order.append(SCRIPTS / "project_style.py")
    order.append(p)
order.append(SCRIPTS / "view_tables.py")


def snapshot():
    """Size and last-changed time of every file in the watched folders."""
    return {f: (f.stat().st_mtime_ns, f.stat().st_size)
            for folder in WATCHED for f in folder.rglob("*") if f.is_file()}


lines = []


def say(text=""):
    print(text, flush=True)
    lines.append(text)


say(f"Run started {datetime.now():%Y-%m-%d %H:%M:%S} with Python {sys.version.split()[0]}; {len(order)} steps")
start_all = time.perf_counter()
all_written = set()
for i, script in enumerate(order, 1):
    say("\n" + "=" * 70 + f"\nStep {i} of {len(order)}: scripts/{script.name}\n" + "=" * 70)
    before = snapshot()
    start = time.perf_counter()
    # a fresh Python session for each script, started in the project folder
    result = subprocess.run([sys.executable, str(script)], cwd=ROOT)
    seconds = time.perf_counter() - start
    after = snapshot()
    written = sorted(f for f in after if before.get(f) != after[f])
    all_written.update(written)
    say(f"\n>>> Step {i} finished: scripts/{script.name} in {seconds:.1f} s; "
        f"{len(written)} file(s) written or changed")
    for f in written:
        say(f"      {f.relative_to(ROOT).as_posix()}")
    if result.returncode != 0:
        say(f"\nSTOPPED: scripts/{script.name} failed (exit code {result.returncode}). Later steps were not run.")
        break

total = time.perf_counter() - start_all
say("\n" + "=" * 70)
say(f"Total time: {total / 60:.1f} minutes ({total:.0f} s)")
say(f"Files written or changed in the whole run: {len(all_written)}")
for f in sorted(all_written):
    say(f"  {f.relative_to(ROOT).as_posix()}")
REPORT.parent.mkdir(parents=True, exist_ok=True)
REPORT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"Saved {REPORT.relative_to(ROOT).as_posix()}")
sys.exit(result.returncode)
