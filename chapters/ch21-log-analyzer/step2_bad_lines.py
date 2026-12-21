from pathlib import Path

from log_pattern import LINE

good, bad = 0, []
for number, line in enumerate(Path("access.log").read_text().splitlines(), start=1):
    if LINE.match(line):
        good += 1
    else:
        bad.append(number)

print(f"{good} lines parsed, unparsed line numbers: {bad}")
