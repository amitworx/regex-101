import re

log = """INFO  started
ERROR disk full
INFO  retrying
ERROR gave up"""

print(re.findall(r"^ERROR.*", log))                    # ^ = start of the whole text only
print(re.findall(r"^ERROR.*", log, flags=re.MULTILINE))  # ^ = start of every line
print(re.findall(r"\w+$", log, flags=re.MULTILINE))    # last word of every line
