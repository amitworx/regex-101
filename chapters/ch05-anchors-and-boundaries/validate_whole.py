import re

codes = ["12345", "1234", "123456", "abc12345", "12345\n"]

for code in codes:
    loose = bool(re.search(r"\d{5}", code))
    anchored = bool(re.search(r"^\d{5}$", code))
    strict = bool(re.search(r"\A\d{5}\Z", code))
    print(f"{code!r:12} loose={loose!s:5} anchored={anchored!s:5} strict={strict}")
