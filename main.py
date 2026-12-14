#!/usr/bin/env python3
"""Friday force-push entry: main rewritten, Friday was the only slot."""
import os
from pathlib import Path
LINE = "Good news: main is now beautifully rewritten; bad news: Friday was the only day I could find to do it."
assert 0 < len(LINE) <= 200 and "\n" not in LINE and LINE.endswith(".")  # force-push gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
