"""Thompson-style matching: track the SET of possible states, never backtrack.

States are positions in the item list. Same tiny syntax as tiny_backtracker,
minus laziness (a set-based engine has no "order" to be lazy about).
"""
from count_steps import search
from tiny_backtracker import fits, parse


def closure(items, states):
    """Add states reachable without reading a character (skipping * items)."""
    stack, seen = list(states), set(states)
    while stack:
        s = stack.pop()
        if s < len(items) and items[s][2] == "*" and s + 1 not in seen:
            seen.add(s + 1)
            stack.append(s + 1)
    return seen


def fullmatch(pattern: str, text: str) -> tuple[bool, int]:
    items, steps = parse(pattern), 0
    states = closure(items, {0})
    for ch in text:
        nxt = set()
        for s in states:
            steps += 1
            if s < len(items) and fits(items[s], ch):
                nxt.add(s if items[s][2] == "*" else s + 1)
        states = closure(items, nxt)
    return len(items) in states, steps


for n in [10, 20, 40]:
    text = "a" * n + "b"
    _, nfa_steps = fullmatch("a*a*a*c", text)
    _, bt_steps = search("a*a*a*c", text)
    print(f"n={n:<3} set-based steps={nfa_steps:<4} backtracking steps={bt_steps}")
