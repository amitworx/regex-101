import re

text = "Call 555-0199 or 555-0123 today."

print(re.sub(r"\d", "#", text))             # replace every match
print(re.sub(r"\d", "#", text, count=3))    # only the first 3
print(re.subn(r"\d{3}-\d{4}", "[phone]", text))  # (new text, number of replacements)
