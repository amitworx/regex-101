import re
from datetime import date

MONTHS = {m: i for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}

FORMATS = [
    re.compile(r"(?P<y>\d{4})[-/](?P<m>\d{1,2})[-/](?P<d>\d{1,2})"),        # 2026-12-21, 2026/12/03
    re.compile(r"(?P<d>\d{1,2})/(?P<m>\d{1,2})/(?P<y>\d{4})"),              # 21/12/2026 (day first)
    re.compile(r"(?P<mon>[A-Za-z]{3})[a-z]* (?P<d>\d{1,2}),? (?P<y>\d{4})"),  # Dec 5 2026
    re.compile(r"(?P<d>\d{1,2}) (?P<mon>[A-Za-z]{3})[a-z]* (?P<y>\d{4})"),    # 3 Jan 2027
]


def to_iso(raw: str) -> str | None:
    for pattern in FORMATS:
        if m := pattern.fullmatch(raw.strip()):
            parts = m.groupdict()
            month = MONTHS[parts["mon"].lower()] if "mon" in parts else int(parts["m"])
            return date(int(parts["y"]), month, int(parts["d"])).isoformat()
    return None



if __name__ == "__main__":
    for raw in ["2026-12-21", "21/12/2026", "Dec 5 2026", "2026/12/03", "3 Jan 2027", "soon"]:
        print(f"{raw:11} -> {to_iso(raw)}")
