import re

text = "Released on 2026-12-21 in London."
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", text)

print(m.group("year"), m.group("month"), m.group("day"))
print(m["day"])         # shortcut for m.group("day")
print(m.groupdict())    # every named group as a dict
print(m.group(1))       # named groups still have numbers
