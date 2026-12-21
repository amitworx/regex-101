"""Chapter 19 exercise solutions. Run this file: it checks itself.

The exercises ask you to translate patterns between flavors. We check the
Python side here; the other languages' answers are in Appendix C.
"""
import re

# 1. The JavaScript string "\\d+\\.\\d+" passed to new RegExp is the regex \d+\.\d+
js_string = "\\d+\\.\\d+"            # what you type inside the quotes...
assert js_string == r"\d+\.\d+"      # ...is this regex
assert re.fullmatch(js_string, "3.14")

# 2. Python (?P<year>\d{4}) becomes (?<year>\d{4}) in JavaScript, PHP, .NET and Rust.
def to_short_names(pattern: str) -> str:
    return re.sub(r"\(\?P<", "(?<", pattern)

assert to_short_names(r"(?P<year>\d{4})-(?P<m>\d\d)") == r"(?<year>\d{4})-(?<m>\d\d)"

# 3. A lookbehind-free version for Rust: capture the number after "$" instead.
assert re.findall(r"\$(\d+)", "cost $5 and $12") == ["5", "12"]

# 4. PHP needs delimiters: /pattern/flags. Python equivalent of '/^hello$/im':
assert re.findall(r"^hello$", "Hello\nhello", flags=re.I | re.M) == ["Hello", "hello"]

print("All checks passed.")
