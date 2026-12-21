import re

text = "This is is a test of the the doubled word finder finder."

# \1 means "the same text that group 1 matched".
print(re.findall(r"\b(\w+) \1\b", text))

# Match a quoted string with either kind of quote, and the SAME closing quote.
quotes = """She said "hi" and 'bye', then "mixed'."""
print([m.group() for m in re.finditer(r"""(["'])(.*?)\1""", quotes)])

# Named backreference
print(re.findall(r"\b(?P<word>\w+) (?P=word)\b", text))
