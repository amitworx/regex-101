"""Chapter 22 exercise solutions. Run this file: it checks itself."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from step3_dates import to_iso  # noqa: E402

# 1. Remove everything in round brackets, and the space before it.
assert re.sub(r"\s*\([^)]*\)", "", "Ada Lovelace (Countess) of Lovelace (UK)") == "Ada Lovelace of Lovelace"

# 2. Support US month-first dates like 12-21-2026 with a hyphen.
us = re.compile(r"(?P<m>\d{1,2})-(?P<d>\d{1,2})-(?P<y>\d{4})")
m = us.fullmatch("12-21-2026")
assert (m["y"], m["m"], m["d"]) == ("2026", "12", "21")
assert to_iso("12-21-2026") is None  # not supported by the chapter's list: add the pattern to FORMATS

# 3. Turn "Last, First" into "First Last" only for rows that have a comma.
names = ["Lovelace, Ada", "Alan Turing", "Hopper,Grace"]
assert [re.sub(r"^\s*([^,]+?)\s*,\s*(.+)$", r"\2 \1", n) for n in names] == ["Ada Lovelace", "Alan Turing", "Grace Hopper"]

# 4. Split a "tags" cell on commas, semicolons or slashes, dropping empty bits.
assert [t for t in re.split(r"\s*[,;/]\s*", "red, green;;blue / ") if t] == ["red", "green", "blue"]

# 5. Remove control characters except tab and newline.
assert re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", "ok\x00\x07 text\tand\nmore") == "ok text\tand\nmore"

print("All checks passed.")
