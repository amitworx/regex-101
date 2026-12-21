import re

# A US phone number, written the usual dense way.
PHONE = re.compile(r"^(?:\+?1[-. ]?)?\(?(\d{3})\)?[-. ]?(\d{3})[-. ]?(\d{4})$")

for s in ["555-867-5309", "(555) 867 5309", "+1.555.867.5309", "867-5309"]:
    m = PHONE.match(s)
    print(f"{s:16} -> {m.groups() if m else None}")
