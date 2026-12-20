import re

text = "aaaa"

for pattern in [r"a+", r"a+?", r"a*", r"a*?", r"a?", r"a??", r"a{2,3}", r"a{2,3}?"]:
    print(f"{pattern:8} -> {re.search(pattern, text).group()!r}")
