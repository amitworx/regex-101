"""Chapter 4 exercise solutions. Run this file: it checks itself."""
import re

# 1. "colour" or "color", "favourite" or "favorite".
assert re.findall(r"favou?rite", "favorite favourite favouurite") == ["favorite", "favourite"]

# 2. US ZIP codes: five digits, optionally a hyphen and four more.
assert re.findall(r"\d{5}(?:-\d{4})?", "10001, 94105-1234, 123") == ["10001", "94105-1234"]

# 3. Words of 3 to 5 lowercase letters (we have no boundaries yet, so test whole strings).
assert [w for w in ["hi", "cat", "horse", "giraffe"] if re.fullmatch(r"[a-z]{3,5}", w)] == ["cat", "horse"]

# 4. The text inside the first pair of brackets.
assert re.search(r"\[(.*?)\]", "a [first] b [second]").group(1) == "first"

# 5. Collapse runs of spaces into one.
assert re.sub(r" {2,}", " ", "too   many    spaces") == "too many spaces"

# 6. Hex colours with {}.
assert re.findall(r"#[0-9a-fA-F]{6}", "#1a2B3c #12345G #00a3e0") == ["#1a2B3c", "#00a3e0"]

print("All checks passed.")
