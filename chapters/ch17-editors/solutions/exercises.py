"""Chapter 17 exercise solutions. Run this file: it checks itself."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from editor_replace import editor_replace  # noqa: E402

# 1. print x  ->  print(x)
assert editor_replace(r"^print (.+)$", "print($1)", "print x\nprint 'hi'") == "print(x)\nprint('hi')"

# 2. Lines that contain TODO but not DONE (search only).
import re
lines = "TODO a\nTODO DONE b\nnothing"
assert re.findall(r"^(?!.*DONE).*TODO.*$", lines, flags=re.M) == ["TODO a"]

# 3. HTML headings to Markdown.
assert editor_replace(r"<h1>(.*?)</h1>", "# $1", "<h1>Intro</h1>\n<h1>Usage</h1>") == "# Intro\n# Usage"

# 4. Wrap numbers in <b></b>.
assert editor_replace(r"\b(\d+)\b", "<b>$1</b>", "3 cats, 10 dogs") == "<b>3</b> cats, <b>10</b> dogs"

print("All checks passed.")
