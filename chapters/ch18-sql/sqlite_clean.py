from setup_db import connect

db = connect()

# Keep only the digits of every phone number.
rows = db.execute(r"SELECT name, regexp_replace(phone, '\D', '') FROM customers").fetchall()
for name, digits in rows:
    print(f"{name:18} {digits or '(none)'}")
