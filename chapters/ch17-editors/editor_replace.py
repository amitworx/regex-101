"""Simulate an editor's regex find-and-replace, so the recipes in Chapter 17 can be tested.

Editors such as VS Code and JetBrains write groups as $1 in the replacement;
Python writes \\1. This helper converts one to the other.
"""
import re


def editor_replace(find: str, replace: str, text: str) -> str:
    python_replacement = re.sub(r"\$(\d+)", r"\\g<\1>", replace.replace("\\", "\\\\"))
    return re.sub(find, python_replacement, text, flags=re.MULTILINE)
