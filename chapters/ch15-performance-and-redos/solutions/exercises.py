"""Chapter 15 exercise solutions. Run this file: it checks itself."""
import re
import time


def quick(pattern: str, text: str) -> bool:
    start = time.perf_counter()
    re.match(pattern, text)
    return time.perf_counter() - start < 0.5


evil = "a" * 5000 + "!"

# 1. Rewrite ^(a+)+$ safely.
assert quick(r"^a+$", evil)

# 2. Rewrite ^(\w+\s?)*$ safely: words separated by single spaces.
assert quick(r"^\w+(?:\s\w+)*$", "a " * 2000 + "!")
assert re.match(r"^\w+(?:\s\w+)*$", "hello big world")

# 3. Possessive version of ^(\d+,?)+$.
assert quick(r"^(?:\d++,?)++$", "1" * 5000 + "x")
assert re.match(r"^(?:\d++,?)++$", "1,22,333")

# 4. Make an email-ish pattern safe: no overlapping classes around the dots.
safe_email = r"^[\w+-]+(?:\.[\w+-]+)*@[\w-]+(?:\.[\w-]+)+$"
assert quick(safe_email, "a" * 5000 + "@")
assert re.match(safe_email, "ada.lovelace@example.co.uk")

print("All checks passed.")
