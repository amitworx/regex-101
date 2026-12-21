import re

prices = "Tea 2.50, cake 3.75, soup 4.00"


def add_tax(m: re.Match[str]) -> str:
    value = float(m.group()) * 1.2
    return f"{value:.2f}"


print(re.sub(r"\d+\.\d{2}", add_tax, prices))

# A lambda works for short jobs.
print(re.sub(r"\b\w", lambda m: m.group().upper(), "the quick brown fox"))
