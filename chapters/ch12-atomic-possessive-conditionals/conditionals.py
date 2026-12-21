import re

# (?(1)yes|no): if group 1 matched, require "yes", otherwise "no".
# Here: if there was an opening bracket, require a closing one.
AREA = re.compile(r"^(\()?\d{3}(?(1)\)|-)\d{4}$")

for s in ["(555)0199", "555-0199", "(555-0199", "555)0199"]:
    print(f"{s:10} {bool(AREA.match(s))}")
