import doctest

import patterns

result = doctest.testmod(patterns)
print(f"{result.attempted} examples tried, {result.failed} failed")
