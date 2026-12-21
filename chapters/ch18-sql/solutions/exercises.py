"""Chapter 18 exercise solutions. Run this file: it checks itself."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from setup_db import connect  # noqa: E402

db = connect()

# 1. Customers whose name has a middle initial or ends with an initial.
assert db.execute(r"SELECT name FROM customers WHERE name REGEXP '\b[A-Z]\.'").fetchall() == [("Linus T.",)]

# 2. UK-style postcodes only (letters first).
uk = db.execute("SELECT id FROM customers WHERE postcode REGEXP '^[A-Z]{1,2}[0-9]'").fetchall()
assert uk == [(1,), (2,), (5,)]

# 3. Upper-case emails (needing cleanup).
assert db.execute("SELECT id FROM customers WHERE email REGEXP '^[^a-z]+$'").fetchall() == [(4,)]

# 4. Strip the area code in brackets from phone numbers.
assert db.execute(r"SELECT regexp_replace(phone, '^\(\d+\)\s*', '') FROM customers WHERE id = 3").fetchone() == ("867-5309",)

print("All checks passed.")
