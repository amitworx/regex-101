import re

# Is this a list of numbers separated by commas, ending in "!"?
pattern_normal = re.compile(r"^(?:\d+,?)+!$")
pattern_atomic = re.compile(r"^(?:\d++,?)++!$")

for text in ["1,22,333!", "1,22,333?"]:
    print(text, bool(pattern_normal.match(text)), bool(pattern_atomic.match(text)))

# Same answers. Chapter 15 measures why the second one is far safer on long input.
