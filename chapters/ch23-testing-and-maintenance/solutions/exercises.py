"""Chapter 23 exercise solutions. Run this file: it checks itself."""
import re
import time

# 1. Write positive and negative examples for a 24-hour time pattern, and check them.
TIME = re.compile(r"(?:[01]\d|2[0-3]):[0-5]\d")
good = ["00:00", "09:30", "23:59"]
bad = ["24:00", "9:30", "12:60", "12:30pm", ""]
assert all(TIME.fullmatch(s) for s in good)
assert not any(TIME.fullmatch(s) for s in bad)

# 2. A timing test that would catch a ReDoS bug.
def fails_fast(pattern: str, text: str, limit: float = 0.1) -> bool:
    start = time.perf_counter()
    re.fullmatch(pattern, text)
    return time.perf_counter() - start < limit

assert fails_fast(r"[a-z]+(?:-[a-z]+)*", "a-" * 20_000 + "!")

# 3. Rewrite a dense pattern in verbose mode, and prove both behave the same.
dense = re.compile(r"^(\d{3})-(\d{3})-(\d{4})$")
verbose = re.compile(r"""
    ^ (\d{3})      # area code
    - (\d{3})      # exchange
    - (\d{4}) $    # line number
""", re.X)
for s in ["555-867-5309", "5558675309", "555-867-530"]:
    assert bool(dense.match(s)) == bool(verbose.match(s))

print("All checks passed.")
