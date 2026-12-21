import re

PHONE = re.compile(r"""
    ^
    (?: \+? 1 [-.\ ]? )?          # optional country code: +1, 1-, 1.
    \(? (?P<area> \d{3} ) \)?     # area code, brackets optional
    [-.\ ]?                       # separator: hyphen, dot or space
    (?P<exchange> \d{3} )         # first three digits
    [-.\ ]?
    (?P<line> \d{4} )             # last four digits
    $
""", re.VERBOSE)

for s in ["555-867-5309", "(555) 867 5309", "+1.555.867.5309", "867-5309"]:
    m = PHONE.match(s)
    print(f"{s:16} -> {m.groupdict() if m else None}")
