import re

line = 'name="Ada Lovelace" role="analyst" note="" city="London"'

# Attempt 1: greedy. One giant match from the first quote to the last.
print(re.findall(r'".*"', line))

# Attempt 2: lazy. Stops at the first closing quote.
print(re.findall(r'".*?"', line))

# Attempt 3: negated class. "Quote, any non-quotes, quote".
print(re.findall(r'"[^"]*"', line))

# Attempt 4: + instead of * skips empty values.
print(re.findall(r'"[^"]+"', line))
