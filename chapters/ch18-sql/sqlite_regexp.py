from setup_db import connect

db = connect()

# x REGEXP y calls our function as regexp(y, x).
query = "SELECT name, email FROM customers WHERE email REGEXP ?"
for row in db.execute(query, [r"^[\w.+-]+@[\w-]+(\.[\w-]+)+$"]):
    print(row)

print("---")
print(db.execute("SELECT name FROM customers WHERE postcode NOT REGEXP '[A-Z]'").fetchall())
