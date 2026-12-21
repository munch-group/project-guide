"""Flag guide pages not verified recently.

Each page's front matter has `verified: YYYY-MM-DD`, the last time someone
checked it against the current setup. Prints a GitHub warning for pages
older than MAX_DAYS (or without the field), and exits 0: the weekly CI run
shows them without failing.

usage: python3 tools/check-verified.py [MAX_DAYS]   (default 182)
"""

import datetime
import pathlib
import re
import sys

max_days = int(sys.argv[1]) if len(sys.argv) > 1 else 182
today = datetime.date.today()
root = pathlib.Path(__file__).resolve().parents[1]
stale = 0
for page in ["index.qmd", *sorted(str(p.relative_to(root)) for p in (root / "guides").glob("*.qmd"))]:
    text = (root / page).read_text()
    m = re.search(r"^---\n.*?^verified:\s*(\d{4}-\d{2}-\d{2})\s*$.*?^---\n", text, re.S | re.M)
    if not m:
        print(f"::warning file={page}::no verified: date in the front matter")
        stale += 1
        continue
    age = (today - datetime.date.fromisoformat(m.group(1))).days
    if age > max_days:
        print(f"::warning file={page}::last verified {m.group(1)} ({age} days ago): check it against the current setup")
        stale += 1
print(f"{stale} page(s) to check")
