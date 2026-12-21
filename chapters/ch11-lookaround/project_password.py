import re

RULES = {
    "at least 12 characters": r"(?=.{12,})",
    "a lowercase letter": r"(?=.*[a-z])",
    "an uppercase letter": r"(?=.*[A-Z])",
    "a digit": r"(?=.*\d)",
    "a symbol": r"(?=.*[^\w\s])",
    "no spaces": r"(?!.*\s)",
}

# All rules in ONE pattern: a chain of lookaheads at the start.
STRONG = re.compile(r"\A" + "".join(RULES.values()) + r".*\Z", re.S)


def problems(password: str) -> list[str]:
    """Return the list of rules the password breaks, for a helpful message."""
    return [name for name, rule in RULES.items() if not re.match(rule, password, re.S)]


for pw in ["hunter2", "Correct-Horse-9", "correct horse battery 9!", "Tr0ub4dor&3xyz"]:
    print(f"{pw:26} strong={bool(STRONG.match(pw))!s:5} missing={problems(pw)}")
