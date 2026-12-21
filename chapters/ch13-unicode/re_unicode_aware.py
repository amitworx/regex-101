import re

text = "Straße, ΣΊΣΥΦΟΣ, naïve, Добрый день, 東京"

print(re.findall(r"\w+", text))
print(re.findall(r"σίσυφος", text, flags=re.I))  # Greek case-insensitive works
print(re.findall(r"strasse", text, flags=re.I))  # but ß does not become "ss"
