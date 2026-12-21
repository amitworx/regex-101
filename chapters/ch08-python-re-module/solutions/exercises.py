"""Chapter 8 exercise solutions. Run this file: it checks itself."""
import re

# 1. Does the string START with a capital letter? Use match.
assert re.match(r"[A-Z]", "Hello") and not re.match(r"[A-Z]", "hello")

# 2. Is the whole string a valid hex number like 0x1F?
assert re.fullmatch(r"0x[0-9A-Fa-f]+", "0x1F") and not re.fullmatch(r"0x[0-9A-Fa-f]+", "0x1G")

# 3. Mask all but the last 4 digits of a card number.
assert re.sub(r"\d(?=\d{4})", "*", "4111111111111111") == "************1111"

# 4. Split on commas, semicolons or pipes, with optional spaces.
assert re.split(r"\s*[,;|]\s*", "a , b;c|  d") == ["a", "b", "c", "d"]

# 5. Double every number with a function replacement.
assert re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "3 cats, 10 dogs") == "6 cats, 20 dogs"

# 6. Count replacements with subn.
assert re.subn(r"colour", "color", "colour, colour, color")[1] == 2

print("All checks passed.")
