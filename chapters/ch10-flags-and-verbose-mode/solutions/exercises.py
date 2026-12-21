"""Chapter 10 exercise solutions. Run this file: it checks itself."""
import re

# 1. Every line starting with "todo", any case.
notes = "TODO: write\nnothing\ntodo later\n  todo indented"
assert re.findall(r"^todo.*", notes, flags=re.I | re.M) == ["TODO: write", "todo later"]

# 2. The same with inline flags only.
assert re.findall(r"(?im)^todo.*", notes) == ["TODO: write", "todo later"]

# 3. Text between BEGIN and END across lines.
doc = "x BEGIN\nline 1\nline 2\nEND y"
assert re.search(r"BEGIN(.*?)END", doc, flags=re.S).group(1) == "\nline 1\nline 2\n"

# 4. Case-insensitive "error" but case-sensitive code like E42.
assert re.findall(r"(?i:error) E\d+", "ERROR E42, error e7, Error E9") == ["ERROR E42", "Error E9"]

# 5. A verbose UK-style postcode pattern (simplified).
POSTCODE = re.compile(r"""
    [A-Z]{1,2} \d [A-Z\d]?   # outward code, e.g. SW1A or M1
    \ ?                      # optional space (escaped in verbose mode)
    \d [A-Z]{2}              # inward code, e.g. 1AA
""", re.X)
assert POSTCODE.findall("SW1A 1AA, M1 1AE, EC1A1BB") == ["SW1A 1AA", "M1 1AE", "EC1A1BB"]

print("All checks passed.")
