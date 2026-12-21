"""Chapter 12 exercise solutions. Run this file: it checks itself."""
import re

# 1. Possessive digits then a digit can never match.
assert re.search(r"\d++\d", "12345") is None
assert re.search(r"\d+\d", "12345").group() == "12345"

# 2. Fix the atomic alternation by ordering.
assert re.findall(r"\b(?>Johnson|John)\b", "John Johnson") == ["John", "Johnson"]

# 3. Optional quotes, but only as a pair.
q = re.compile(r"^(')?\w+(?(1)')$")
assert [bool(q.match(s)) for s in ["'abc'", "abc", "'abc", "abc'"]] == [True, True, False, False]

# 4. Words in square brackets, or bare words, using a conditional.
w = re.compile(r"(\[)?\b\w+\b(?(1)\])")
assert [m.group() for m in w.finditer("[one] two [three")] == ["[one]", "two", "three"]

# 5. Atomic group equivalent of a possessive.
assert re.fullmatch(r"(?>\w+):\d+", "port:8080") is not None

print("All checks passed.")
