"""Chapter 5 exercise solutions. Run this file: it checks itself."""
import re

# 1. Lines that end with a question mark.
text = "Is it?\nIt is.\nWhy?"
assert re.findall(r"^.*\?$", text, flags=re.MULTILINE) == ["Is it?", "Why?"]

# 2. Validate a 4-digit PIN (whole string, no trailing newline allowed).
def is_pin(s: str) -> bool:
    return re.search(r"\A\d{4}\Z", s) is not None

assert [is_pin(s) for s in ["1234", "12345", "123", "1234\n"]] == [True, False, False, False]

# 3. Whole word "is" only.
assert len(re.findall(r"\bis\b", "This is it, is it? Isis")) == 2

# 4. Words ending in "ing".
assert re.findall(r"\b\w+ing\b", "sing a song while singing and bring things") == ["sing", "singing", "bring"]

# 5. Replace the whole word "cat" with "dog".
assert re.sub(r"\bcat\b", "dog", "cat catalog bobcat cat.") == "dog catalog bobcat dog."

print("All checks passed.")
