from editor_replace import editor_replace

RECIPES = [
    ("Trim trailing spaces", r"[ \t]+$", "", "total = 1   \nprint(total)\t"),
    ("Swap two arguments", r"move\((\w+), (\w+)\)", "move($2, $1)", "move(x, y); move(a, b)"),
    ("Quote a list of words", r"^(\w+)$", '"$1",', "red\ngreen\nblue"),
    ("var to const", r"\bvar\s+(\w+)\s*=", "const $1 =", "var total = 0;\nvar  name= 'Ada';"),
    ("Markdown links to HTML", r"\[([^\]]+)\]\(([^)]+)\)", '<a href="$2">$1</a>',
     "See [the docs](https://example.com)."),
    ("Delete empty lines", r"^\s*\n", "", "a\n\n\nb\n   \nc"),
    ("CSV row to a dict", r"^(\w+),(\d+)$", '{"name": "$1", "age": $2},', "ada,36\nalan,41"),
]

for title, find, replace, before in RECIPES:
    after = editor_replace(find, replace, before)
    print(f"# {title}\n{before}\n  -->\n{after}\n")
