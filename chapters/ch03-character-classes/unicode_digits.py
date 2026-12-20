import re

text = "Prices: 42, ٤٢ (Arabic-Indic), ४२ (Devanagari)"

print(re.findall(r"\d+", text))                # Unicode digits count in Python str patterns
print(re.findall(r"\d+", text, flags=re.ASCII))  # only 0-9
print(re.findall(r"[0-9]+", text))             # an explicit range is always ASCII
