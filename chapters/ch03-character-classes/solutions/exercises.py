"""Chapter 3 exercise solutions. Run this file: it checks itself."""
import re

# 1. Match "colour" and "color"? Not yet (needs ?). Match "licence" and "license".
assert re.findall(r"licen[cs]e", "licence license licenze") == ["licence", "license"]

# 2. Every character that is not a letter or a space.
assert "".join(re.findall(r"[^a-zA-Z ]", "Hi there, it's 5pm!")) == ",'5!"

# 3. A time like 09:30 (two digits, colon, two digits).
assert re.findall(r"\d\d:\d\d", "Meet 09:30 or 14:05, not 9:3") == ["09:30", "14:05"]

# 4. A hex digit, case-insensitive.
assert re.findall(r"[\da-fA-F]", "zG9fA") == ["9", "f", "A"]

# 5. Find a plus or minus sign followed by a digit.
assert re.findall(r"[+-]\d", "x+1 y-2 z*3") == ["+1", "-2"]

# 6. Only ASCII digits.
assert re.findall(r"[0-9]", "1٢3") == ["1", "3"]

print("All checks passed.")
