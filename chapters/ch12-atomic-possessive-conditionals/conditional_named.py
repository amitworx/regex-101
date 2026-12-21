import re

# Optional angle brackets around an email address, but only as a pair.
EMAIL = re.compile(r"^(?P<open><)?[\w.+-]+@[\w-]+(?:\.[\w-]+)+(?(open)>)$")

for s in ["ada@example.com", "<ada@example.com>", "<ada@example.com", "ada@example.com>"]:
    print(f"{s:20} {bool(EMAIL.match(s))}")
