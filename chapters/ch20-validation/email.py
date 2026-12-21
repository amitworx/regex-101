import re

# A pragmatic email check: something@something.something, no spaces, one @.
EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")

# The pattern browsers use for <input type="email"> (from the HTML standard).
HTML5 = re.compile(
    r"[a-zA-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?"
    r"(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*"
)

for s in ["ada@example.com", "a.b+tag@mail.co.uk", "no-at-sign", "two@@signs.com",
          "spaces in@x.com", "user@localhost", "o'brien@example.ie"]:
    print(f"{s:20} pragmatic={bool(EMAIL.fullmatch(s))!s:5} html5={bool(HTML5.fullmatch(s))}")
