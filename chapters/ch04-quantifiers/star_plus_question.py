import re

words = ["ct", "cat", "caat", "caaat"]

for pattern in [r"ca*t", r"ca+t", r"ca?t"]:
    matching = [w for w in words if re.fullmatch(pattern, w)]
    print(f"{pattern:6} matches {matching}")
