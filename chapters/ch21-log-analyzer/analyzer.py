"""Analyse an access log: python analyzer.py [path]"""
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from log_pattern import LINE

SUSPICIOUS = re.compile(r"wp-login|\.env|/admin|\.\./|<script", re.IGNORECASE)


@dataclass
class Request:
    ip: str
    path: str
    status: int
    seconds: float


def parse(lines) -> tuple[list[Request], int]:
    """Return the requests from the good lines, and the number of bad lines."""
    requests, bad = [], 0
    for line in lines:
        m = LINE.match(line.rstrip("\n"))
        if not m:
            bad += 1
            continue
        path = re.sub(r"\?.*", "", m["path"])          # drop the query string
        requests.append(Request(m["ip"], path, int(m["status"]), float(m["seconds"] or 0)))
    return requests, bad


def report(path: Path) -> None:
    with path.open(encoding="utf-8") as f:
        requests, bad = parse(f)
    statuses = Counter(f"{r.status // 100}xx" for r in requests)
    print(f"Requests: {len(requests)}  (unparsed lines: {bad})")
    print("By status:", dict(sorted(statuses.items())))
    print("Top paths:", Counter(r.path for r in requests).most_common(2))
    errors = [r for r in requests if r.status >= 500]
    print(f"Server errors: {len(errors)} ({len(errors) / len(requests):.0%})")
    slow = sorted((r for r in requests if r.seconds >= 1), key=lambda r: -r.seconds)
    print("Slow (>=1s):", [(r.path, r.seconds) for r in slow])
    probes = Counter(r.ip for r in requests if SUSPICIOUS.search(r.path))
    print("Suspicious IPs:", dict(probes))


if __name__ == "__main__":
    report(Path(sys.argv[1] if len(sys.argv) > 1 else "access.log"))
