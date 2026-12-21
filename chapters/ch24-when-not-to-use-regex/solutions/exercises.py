"""Chapter 24 exercise solutions. Run this file: it checks itself."""
import json
import re
from html.parser import HTMLParser
from urllib.parse import parse_qs, urlsplit

# 1. Replace a regex with a string method.
filename = "report.final.pdf"
assert filename.endswith(".pdf") == bool(re.search(r"\.pdf$", filename))

# 2. Get every image src from HTML with html.parser.
class Images(HTMLParser):
    def __init__(self):
        super().__init__()
        self.srcs = []
    def handle_starttag(self, tag, attrs):
        if tag == "img":
            self.srcs.append(dict(attrs)["src"])

p = Images()
p.feed('<img src="a.png"><IMG alt="x" SRC=\'b.png\'><!-- <img src="c.png"> -->')
assert p.srcs == ["a.png", "b.png"]

# 3. Read a query string parameter properly.
url = "https://example.com/search?q=regex+101&page=2&q=extra"
assert parse_qs(urlsplit(url).query) == {"q": ["regex 101", "extra"], "page": ["2"]}

# 4. Pull a value out of JSON safely.
assert json.loads('{"msg": "say \\"hi\\""}')["msg"] == 'say "hi"'

print("All checks passed.")
