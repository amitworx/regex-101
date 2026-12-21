import re

text = "Start 2026-12-21, end 2027-01-05."
DATE = re.compile(r"(?P<y>\d{4})-(?P<m>\d{2})-(?P<d>\d{2})")   # raw string: no doubling

print(DATE.search(text)["y"])                                  # first match
print(", ".join(m.group() for m in DATE.finditer(text)))       # every match
print(DATE.sub(r"\g<d>/\g<m>/\g<y>", text))                    # \g<name> in replacements

print("valid" if re.fullmatch(r"\d{4}", "2026\n") else "invalid")  # fullmatch: whole string
