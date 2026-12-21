import re

pattern = r"(\d+)(?:\.(\d+))?"

for text in ["3.14", "42"]:
    m = re.fullmatch(pattern, text)
    print(text, "->", m.groups(), m.groups(default="0"))
