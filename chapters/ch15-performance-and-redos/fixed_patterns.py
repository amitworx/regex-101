import re
import time

text = "a" * 100_000 + "?"

for name, pattern in [
    ("no nesting", r"^\w+!$"),
    ("possessive", r"^(?:\w++)+!$"),
    ("atomic", r"^(?>(\w+)+)!$"),
]:
    start = time.perf_counter()
    result = re.match(pattern, text)
    fast = time.perf_counter() - start < 0.5
    print(f"{name:11} result={result}  fast={fast}")
