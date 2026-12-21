import re

report = """Meeting notes 2026-12-21
Next review: 2027-01-05. Budget due 2027-03-31.
Not a date: 2027-13-45 or 26-12-21."""

DATE = re.compile(r"\b(?P<year>\d{4})-(?P<month>0[1-9]|1[0-2])-(?P<day>0[1-9]|[12]\d|3[01])\b")
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def friendly(m: re.Match[str]) -> str:
    month = MONTHS[int(m["month"]) - 1]
    return f"{int(m['day'])} {month} {m['year']}"


print(DATE.sub(friendly, report))
print([m.groupdict() for m in DATE.finditer(report)][:1])
