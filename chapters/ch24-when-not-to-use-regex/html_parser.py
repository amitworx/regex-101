from html.parser import HTMLParser


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.links.append(dict(attrs).get("href"))


html = """
<a href="/home">Home</a>
<a class="nav" href='/about'>About</a>
<a
   href="/contact">Contact</a>
<!-- <a href="/old">Old link</a> -->
<a href="/search?q=a>b">Search</a>
"""

parser = LinkCollector()
parser.feed(html)
print(parser.links)
