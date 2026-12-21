import re

samples = ["  ada   LOVELACE ", "margaret\t\thamilton", "  45 ", "line one\r\nline two"]

for s in samples:
    clean = re.sub(r"\s+", " ", s).strip()   # every run of whitespace -> one space
    print(f"{s!r:26} -> {clean!r}")
