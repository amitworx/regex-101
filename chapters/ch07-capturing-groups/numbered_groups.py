import re

text = "Released on 2026-12-21 in London."
m = re.search(r"(\d{4})-(\d{2})-(\d{2})", text)

print(m.group(0))   # the whole match
print(m.group(1))   # first group: year
print(m.group(2))   # second group: month
print(m.group(3))   # third group: day
print(m.groups())   # all groups as a tuple
print(m.span(1))    # where group 1 is in the text
