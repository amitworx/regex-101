import re

PHONE = re.compile(r"(?P<area>\d{3})-(?P<line>\d{4})")

print(PHONE.pattern)
print(PHONE.groups, PHONE.groupindex)
print(PHONE.findall("555-0199, 555-0123"))

# Compiled patterns accept pos and endpos to search only part of a string.
text = "555-0199, 555-0123"
print(PHONE.search(text, pos=5))
