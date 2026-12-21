"""Shared helper: an in-memory SQLite database with a customers table and a REGEXP function."""
import re
import sqlite3

ROWS = [
    (1, "Ada Lovelace", "ada@example.com", "+44 20 7946 0958", "SW1A 1AA"),
    (2, "Alan Turing", "alan.turing@example.org", "020-7946-0018", "M1 1AE"),
    (3, "Grace Hopper", "grace@navy", "(555) 867-5309", "10001"),
    (4, "Linus T.", "LINUS@EXAMPLE.COM", "555 0199", "94105-1234"),
    (5, "Margaret Hamilton", "margaret@example.com", "", "EC1A 1BB"),
]


def regexp(pattern: str, value: str | None) -> bool:
    return value is not None and re.search(pattern, value) is not None


def connect() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    # SQLite has REGEXP syntax but no implementation: we register one.
    db.create_function("REGEXP", 2, regexp, deterministic=True)
    db.create_function("regexp_replace", 3, lambda s, p, r: re.sub(p, r, s), deterministic=True)
    db.execute("CREATE TABLE customers (id, name, email, phone, postcode)")
    db.executemany("INSERT INTO customers VALUES (?, ?, ?, ?, ?)", ROWS)
    return db
