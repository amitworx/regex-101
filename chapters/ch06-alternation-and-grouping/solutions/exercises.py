"""Chapter 6 exercise solutions. Run this file: it checks itself."""
import re

# 1. Yes or no answers, in any common form.
answers = ["yes", "y", "no", "n", "maybe", "Yes", "nope"]
assert [a for a in answers if re.fullmatch(r"(?:y|yes|n|no)", a, flags=re.I)] == ["yes", "y", "no", "n", "Yes"]

# 2. Weekday abbreviations or full names.
pattern = r"\b(?:Mon|Tues?|Wed(?:nes)?|Thu(?:rs)?|Fri|Sat(?:ur)?|Sun)(?:day)?\b"
assert re.findall(pattern, "Mon Tuesday Wed Thursday Funday Sun") == ["Mon", "Tuesday", "Wed", "Thursday", "Sun"]

# 3. Fix the precedence bug: lines that are exactly "start" or "stop".
assert [s for s in ["start", "stop", "restart", "stopped"] if re.search(r"^(?:start|stop)$", s)] == ["start", "stop"]

# 4. findall returning whole matches, not groups.
assert re.findall(r"\d+(?:px|em|rem)", "10px 2em 3rem 4pt") == ["10px", "2em", "3rem"]

# 5. Order of alternatives.
assert re.findall(r"\b(?:Mr|Mrs|Ms|Dr)\.? \w+", "Mrs Smith, Mr. Jones, Dr Who") == ["Mrs Smith", "Mr. Jones", "Dr Who"]

print("All checks passed.")
