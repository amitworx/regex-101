import re

LINE = re.compile(r"""
    ^
    (?P<date>  \d{4}-\d{2}-\d{2} ) \s
    (?P<time>  \d{2}:\d{2}:\d{2} ) \s+
    (?P<level> DEBUG|INFO|WARN(?:ING)?|ERROR|CRITICAL ) \s+
    \[ (?P<module> [\w.]+ ) \] \s+     # module name in square brackets
    (?P<message> .* )                  # everything else
    $
""", re.VERBOSE | re.MULTILINE)

log = """2026-12-21 09:15:02 INFO  [app.server] Listening on port 8080
2026-12-21 09:15:09 WARNING [app.db] Slow query: 2.4s
2026-12-21 09:16:44 ERROR [app.payments] Card declined for order 1042"""

for m in LINE.finditer(log):
    print(m["time"], m["level"], m["module"], "|", m["message"])
