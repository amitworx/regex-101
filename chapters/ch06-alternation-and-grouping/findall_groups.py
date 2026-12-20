import re

text = "files: report.pdf, photo.jpg, notes.txt"

# A capturing group (...) changes what findall returns: only the group!
print(re.findall(r"\w+\.(pdf|jpg)", text))

# A non-capturing group (?:...) groups without capturing.
print(re.findall(r"\w+\.(?:pdf|jpg)", text))
