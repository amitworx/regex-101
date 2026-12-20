import re

text = "The cat sat on the mat."

# A dot means "any single character", so ".at" describes cat, sat and mat.
print(re.findall(".at", text))
