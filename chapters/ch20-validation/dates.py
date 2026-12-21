import re
from datetime import date

SHAPE = re.compile(r"(?P<y>\d{4})-(?P<m>0[1-9]|1[0-2])-(?P<d>0[1-9]|[12]\d|3[01])")


def valid_date(s: str) -> bool:
    m = SHAPE.fullmatch(s)
    if not m:
        return False
    try:                       # regex checked the shape; datetime checks the calendar
        date(int(m["y"]), int(m["m"]), int(m["d"]))
        return True
    except ValueError:
        return False


for s in ["2026-12-21", "2026-02-29", "2028-02-29", "2026-13-01", "2026-04-31", "21/12/2026"]:
    print(f"{s:11} shape={bool(SHAPE.fullmatch(s))!s:5} real={valid_date(s)}")
