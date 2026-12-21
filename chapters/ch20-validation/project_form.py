import re
from datetime import date

RULES = {
    "username": (r"[a-z][a-z0-9_]{2,19}", "3-20 characters: lowercase letters, digits, _; start with a letter"),
    "email": (r"[^@\s]+@[^@\s]+\.[^@\s]+", "must look like name@example.com"),
    "postcode": (r"[A-Z]{1,2}\d[A-Z\d]? ?\d[A-Z]{2}", "must be a UK postcode, e.g. SW1A 1AA"),
    "birthday": (r"\d{4}-\d{2}-\d{2}", "use YYYY-MM-DD"),
}


def validate(form: dict[str, str]) -> dict[str, str]:
    errors = {}
    for field, (pattern, message) in RULES.items():
        value = form.get(field, "").strip()
        if not re.fullmatch(pattern, value):
            errors[field] = message
    if "birthday" not in errors:                       # shape is OK, now check meaning
        try:
            if date.fromisoformat(form["birthday"]) > date.today():
                errors["birthday"] = "can't be in the future"
        except ValueError:
            errors["birthday"] = "not a real date"
    return errors


good = {"username": "ada_l", "email": "ada@example.com", "postcode": "SW1A 1AA", "birthday": "1815-12-10"}
bad = {"username": "1ada", "email": "ada@", "postcode": "sw1a 1aa", "birthday": "1815-02-30"}

print("good form:", validate(good))
for field, message in validate(bad).items():
    print(f"{field:9} {message}")
