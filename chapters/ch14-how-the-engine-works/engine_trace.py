from tiny_backtracker import fits, parse


def match_here(items, text, pos, trace, depth=0):
    """Try to match items starting at text[pos]. Returns the end position or None."""
    trace.append(f"{'  ' * depth}try {''.join(k[1] or '.' for k in items) or '(end)'!r:8} at {pos}")
    if not items:
        return pos
    item, rest = items[0], items[1:]
    if item[2] == "":                                   # exactly one
        if pos < len(text) and fits(item, text[pos]):
            return match_here(rest, text, pos + 1, trace, depth)
        return None
    run = pos                                           # how far could the * go?
    while run < len(text) and fits(item, text[run]):
        run += 1
    order = range(run, pos - 1, -1) if item[2] == "*" else range(pos, run + 1)
    for end in order:                                   # greedy: longest first; lazy: shortest
        result = match_here(rest, text, end, trace, depth + 1)
        if result is not None:
            return result
        trace.append(f"{'  ' * (depth + 1)}backtrack")
    return None


trace: list[str] = []
end = match_here(parse("a*ab"), "aaab", 0, trace)
print("\n".join(trace))
print("matched:", "aaab"[:end])
