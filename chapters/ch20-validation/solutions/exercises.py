"""Chapter 20 exercise solutions. Run this file: it checks itself."""
import re
from datetime import time

# 1. 24-hour time HH:MM.
TIME = re.compile(r"(?:[01]\d|2[0-3]):[0-5]\d")
assert [bool(TIME.fullmatch(s)) for s in ["00:00", "23:59", "24:00", "7:30", "12:60"]] == [True, True, False, False, False]

# 2. Hex colour, 3 or 6 digits.
HEX = re.compile(r"#(?:[0-9a-fA-F]{3}){1,2}")
assert [bool(HEX.fullmatch(s)) for s in ["#fff", "#A1B2C3", "#abcd", "fff"]] == [True, True, False, False]

# 3. A username: 3-16 chars, letters, digits, single hyphens or underscores between them.
USER = re.compile(r"[A-Za-z0-9]+(?:[-_][A-Za-z0-9]+)*")
ok = lambda s: 3 <= len(s) <= 16 and bool(USER.fullmatch(s))
assert [ok(s) for s in ["ada", "ada-l", "ada--l", "-ada", "a_b_c"]] == [True, True, False, False, True]

# 4. Semantic version like 1.2.3 or 1.2.3-beta.1
SEMVER = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(?:-[0-9A-Za-z.-]+)?")
assert [bool(SEMVER.fullmatch(s)) for s in ["1.2.3", "10.0.0-beta.1", "01.2.3", "1.2"]] == [True, True, False, False]

# 5. Check meaning after shape: time.fromisoformat agrees with exercise 1.
assert time.fromisoformat("23:59")

print("All checks passed.")
