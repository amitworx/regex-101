from setup_db import connect

db = connect()

CHECKS = {
    "email": r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$",
    "phone": r"^\+?[\d\s()-]{7,}$",
    "postcode": r"^([A-Z]{1,2}\d[A-Z\d]? \d[A-Z]{2}|\d{5}(-\d{4})?)$",
}

for column, pattern in CHECKS.items():
    bad = db.execute(
        f"SELECT id, {column} FROM customers WHERE {column} NOT REGEXP ? OR {column} = ''",
        [pattern],
    ).fetchall()
    print(f"{column:9} {len(bad)} problem(s): {bad}")
