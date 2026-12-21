"""Chapter 7 exercise solutions. Run this file: it checks itself."""
import re

# 1. Split "Lovelace, Ada" into first and last names.
m = re.fullmatch(r"(\w+), (\w+)", "Lovelace, Ada")
assert (m.group(2), m.group(1)) == ("Ada", "Lovelace")

# 2. Named groups for an email's user and domain.
m = re.search(r"(?P<user>[\w.+-]+)@(?P<domain>[\w-]+(?:\.[\w-]+)+)", "Write to ada.l@example.co.uk now")
assert m.groupdict() == {"user": "ada.l", "domain": "example.co.uk"}

# 3. key=value pairs into a dict.
assert dict(re.findall(r"(\w+)=(\w+)", "a=1 b=two c=3")) == {"a": "1", "b": "two", "c": "3"}

# 4. Remove doubled words.
assert re.sub(r"\b(\w+)( \1\b)+", r"\1", "the the the cat sat sat down") == "the cat sat down"

# 5. Swap "Last, First" to "First Last" for every name.
assert re.sub(r"(\w+), (\w+)", r"\2 \1", "Hopper, Grace; Turing, Alan") == "Grace Hopper; Alan Turing"

# 6. Repeated letters like "ll" or "ee".
assert re.findall(r"((\w)\2)", "balloon free") == [("ll", "l"), ("oo", "o"), ("ee", "e")]

print("All checks passed.")
