"""Chapter 11 exercise solutions. Run this file: it checks itself."""
import re

# 1. Words followed by a colon, without the colon.
assert re.findall(r"\w+(?=:)", "name: Ada, age: 36") == ["name", "age"]

# 2. Numbers after "#", without the "#".
assert re.findall(r"(?<=#)\d+", "issues #12, #345 and 678") == ["12", "345"]

# 3. "file" not followed by ".txt".
assert re.findall(r"\bfile\b(?!\.txt)", "file.txt file.csv file") == ["file", "file"]

# 4. A string with at least one digit and at least one letter, any order.
check = re.compile(r"\A(?=.*\d)(?=.*[A-Za-z]).+\Z")
assert [bool(check.match(s)) for s in ["abc", "123", "a1", "1a"]] == [False, False, True, True]

# 5. Add thousands separators.
assert re.sub(r"\B(?=(?:\d{3})+(?!\d))", ",", "9876543210") == "9,876,543,210"

# 6. Replace "colour" with "color" only when not inside "watercolour".
assert re.sub(r"(?<!water)colour", "color", "colour watercolour colourful") == "color watercolour colorful"

print("All checks passed.")
