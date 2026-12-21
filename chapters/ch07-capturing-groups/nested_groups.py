import re

# Groups are numbered by the position of their OPENING bracket.
m = re.search(r"((\d{3})-(\d{4}))", "Call 555-0199 today")

for n in range(4):
    print(n, m.group(n))
