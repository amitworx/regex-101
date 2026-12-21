"""The pattern for one line of an access log in "combined" format, plus a response time."""
import re

LINE = re.compile(r"""
    ^
    (?P<ip>      [0-9a-fA-F.:]+ ) \s           # IPv4 or IPv6 address
    \S+ \s                                     # identity (almost always "-")
    (?P<user>    \S+ ) \s                      # logged-in user, or "-"
    \[ (?P<time> [^\]]+ ) \] \s                # [21/Dec/2026:09:15:02 +0000]
    " (?P<method> [A-Z]+ ) \s
      (?P<path>   [^\s"]+ ) \s
      HTTP/ (?P<http> [\d.]+ ) " \s            # "GET /index.html HTTP/1.1"
    (?P<status>  \d{3} ) \s
    (?P<bytes>   \d+ | - ) \s
    " (?P<referrer> [^"]* ) " \s
    " (?P<agent>    [^"]* ) "
    (?: \s (?P<seconds> \d+\.\d+ ) )?          # optional response time
    $
""", re.VERBOSE)
