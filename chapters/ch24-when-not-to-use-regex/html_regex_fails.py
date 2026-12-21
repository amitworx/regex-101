import re

html = """
<a href="/home">Home</a>
<a class="nav" href='/about'>About</a>
<a
   href="/contact">Contact</a>
<!-- <a href="/old">Old link</a> -->
<a href="/search?q=a>b">Search</a>
"""

print(re.findall(r'<a href="([^"]*)">', html))
