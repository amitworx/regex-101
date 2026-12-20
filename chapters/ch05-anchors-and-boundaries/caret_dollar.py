import re

for text in ["Hello world", "Say Hello", "Hello"]:
    starts = bool(re.search(r"^Hello", text))
    ends = bool(re.search(r"Hello$", text))
    whole = bool(re.search(r"^Hello$", text))
    print(f"{text!r:14} starts={starts!s:5} ends={ends!s:5} whole={whole}")
