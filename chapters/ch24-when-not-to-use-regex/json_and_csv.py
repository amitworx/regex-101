import csv
import io
import json
import re

data = '{"name": "Ada \\"the Countess\\"", "tags": ["math", "code"], "nested": {"name": "inner"}}'

# A regex for "the name value" grabs the wrong thing as soon as quotes are escaped.
print(re.findall(r'"name": "([^"]*)"', data))
print(json.loads(data)["name"])

rows = 'name,quote\nAda,"Hello, world"\nAlan,"Line one\nline two"\n'
print(re.split(r",", rows.splitlines()[1]))            # regex splits inside quotes
print(list(csv.reader(io.StringIO(rows)))[1:])         # csv understands quoting and newlines
