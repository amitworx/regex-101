from setup_db import connect

db = connect()

# LIKE has only two wildcards: % (any run) and _ (one character).
print(db.execute("SELECT name FROM customers WHERE email LIKE '%@example.%'").fetchall())

# REGEXP can say more: example.com or example.org, case-sensitively.
print(db.execute(r"SELECT name FROM customers WHERE email REGEXP '@example\.(com|org)$'").fetchall())
