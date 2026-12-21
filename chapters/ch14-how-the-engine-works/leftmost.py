import re

# Rule 1: the match that STARTS earliest wins, whatever the pattern order.
print(re.search(r"cat|dog", "hotdog and cat").group())

# Rule 2: at that start position, the first alternative that works wins.
print(re.search(r"a|ab", "xab").group())

# Rule 3: greedy quantifiers take the longest that still works.
print(re.search(r"a+", "baaad").group())
