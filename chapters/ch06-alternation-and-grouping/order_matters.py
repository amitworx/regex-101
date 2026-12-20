import re

text = "I write JavaScript and Java."

print(re.findall(r"Java|JavaScript", text))      # first alternative that fits wins
print(re.findall(r"JavaScript|Java", text))      # put the longer one first
print(re.findall(r"\b(?:Java|JavaScript)\b", text))  # or fence with boundaries
