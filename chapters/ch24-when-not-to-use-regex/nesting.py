import re

# Regex can't count, so it can't match nested brackets of unknown depth.
text = "f(a, g(b, c), d) and h(e)"
print(re.findall(r"\w+\([^()]*\)", text))   # only innermost calls
print(re.findall(r"\w+\(.*?\)", text))      # stops at the first ")", wrong


def outer_calls(s: str) -> list[str]:
    """A tiny hand-written scanner: count the depth instead."""
    calls, depth, start = [], 0, None
    for i, ch in enumerate(s):
        if ch == "(":
            if depth == 0:
                start = re.search(r"\w+$", s[:i]).start()   # regex still helps for the name
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                calls.append(s[start:i + 1])
    return calls


print(outer_calls(text))
