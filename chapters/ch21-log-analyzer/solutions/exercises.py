"""Chapter 21 exercise solutions. Run this file: it checks itself."""
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
from log_pattern import LINE  # noqa: E402

lines = (HERE / "access.log").read_text().splitlines()
matches = [m for m in map(LINE.match, lines) if m]

# 1. Requests per hour, using the time field.
hours = Counter(re.search(r":(\d{2}):", m["time"]).group(1) for m in matches)
assert hours == {"09": 10, "10": 2}

# 2. Requests per user agent family (text before the first "/").
agents = Counter(re.match(r"[^/ ]+", m["agent"]).group() for m in matches)
assert agents.most_common(1) == [("Mozilla", 6)]

# 3. Total bytes served, treating "-" as 0.
assert sum(int(m["bytes"]) for m in matches if m["bytes"] != "-") == 28032

# 4. Only API requests, with query strings.
assert [m["path"] for m in matches if re.match(r"/api/", m["path"]) and "?" in m["path"]] == [
    "/api/orders?page=2", "/api/orders?page=3"]

print("All checks passed.")
