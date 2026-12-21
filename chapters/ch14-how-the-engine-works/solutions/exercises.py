"""Chapter 14 exercise solutions. Run this file: it checks itself."""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from count_steps import search  # noqa: E402

# 1. Which match wins? Earliest start, then first alternative.
assert re.search(r"ab|b", "cab").group() == "ab"
assert re.search(r"b|ab", "cab").group() == "ab"   # "ab" starts earlier than "b"

# 2. Greedy vs lazy on the same text give different matches.
assert search('a.*b', "axxbxxb")[0] == "axxbxxb"
assert search('a.*?b', "axxbxxb")[0] == "axxb"

# 3. The negated class never needs more steps than the lazy version here.
text = 'x "one" "two" "three"'
assert search('"[^"]*"', text)[1] <= search('".*?"', text)[1]

print("All checks passed.")
