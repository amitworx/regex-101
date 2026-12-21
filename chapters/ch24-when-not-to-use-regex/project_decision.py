"""A checklist, as code: which tool fits this text job?"""


def choose_tool(*, fixed_text: bool, structured_format: str | None, nested: bool,
                needs_meaning: bool) -> str:
    if structured_format:
        return f"use a parser made for {structured_format}"
    if nested:
        return "use a real parser (or a small hand-written scanner)"
    if fixed_text:
        return "use string methods: in, startswith, split, replace"
    if needs_meaning:
        return "use regex for the shape, then code or a library for the meaning"
    return "use a regex"


jobs = {
    "does the line contain 'ERROR'?": dict(fixed_text=True, structured_format=None, nested=False, needs_meaning=False),
    "get all links from a web page": dict(fixed_text=False, structured_format="HTML", nested=True, needs_meaning=False),
    "find phone numbers in emails": dict(fixed_text=False, structured_format=None, nested=False, needs_meaning=False),
    "check a birthday is a real date": dict(fixed_text=False, structured_format=None, nested=False, needs_meaning=True),
    "evaluate (1 + (2 * 3))": dict(fixed_text=False, structured_format=None, nested=True, needs_meaning=False),
}

for job, facts in jobs.items():
    print(f"{job:34} -> {choose_tool(**facts)}")
