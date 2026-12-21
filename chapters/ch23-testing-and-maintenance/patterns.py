"""A small, documented library of patterns.

Each pattern has a name, a comment for every part, and examples that doctest checks:

>>> bool(UK_POSTCODE.fullmatch("SW1A 1AA"))
True
>>> bool(UK_POSTCODE.fullmatch("SW1A1AA"))
True
>>> bool(UK_POSTCODE.fullmatch("12345"))
False
>>> ISO_DATE.fullmatch("2026-12-21").groupdict()
{'year': '2026', 'month': '12', 'day': '21'}
"""
import re

UK_POSTCODE = re.compile(r"""
    [A-Z]{1,2} \d [A-Z\d]?    # outward code: area, district (SW1A, M1, EC1A)
    \ ?                       # optional space
    \d [A-Z]{2}               # inward code: sector and unit (1AA)
""", re.VERBOSE)

ISO_DATE = re.compile(r"""
    (?P<year>  \d{4} ) -
    (?P<month> 0[1-9] | 1[0-2] ) -
    (?P<day>   0[1-9] | [12]\d | 3[01] )
""", re.VERBOSE)

HEX_COLOUR = re.compile(r"\#(?:[0-9a-fA-F]{3}){1,2}", re.VERBOSE)
