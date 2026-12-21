import re

text = "Ada: 36, Alan: 41, Grace: 85"

for m in re.finditer(r"(?P<name>\w+): (?P<age>\d+)", text):
    print(f"{m['name']:>6} is {m['age']} (found at {m.start()})")
