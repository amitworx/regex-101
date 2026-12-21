import re

# Python's lookbehind must have a fixed width...
for pattern in [r"(?<=USD|EUR)\d+", r"(?<=\$|USD )\d+", r"(?<=\w+ )\d+"]:
    try:
        re.compile(pattern)
        print(f"{pattern:20} ok")
    except re.error as err:
        print(f"{pattern:20} error: {err.msg}")

# ...but separate lookbehinds per length work fine.
print(re.findall(r"(?:(?<=\$)|(?<=USD ))\d+", "$5 USD 7 EUR 9"))
