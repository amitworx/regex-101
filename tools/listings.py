"""Find and run every book listing, so tests and the regen script share one definition.

A listing is a file in chapters/ with a sibling .out file holding its exact expected output.
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHAPTERS = ROOT / "chapters"

RUNNERS = {
    ".py": lambda p: [sys.executable, p.name],
    ".mjs": lambda p: ["node", p.name],
    ".sh": lambda p: [shutil.which("bash") or "bash", p.name],
    ".php": lambda p: ["php", p.name],
}
NEEDS = {".mjs": "node", ".sh": "bash", ".php": "php"}


def listings() -> list[Path]:
    return sorted(p for p in CHAPTERS.rglob("*") if p.suffix in RUNNERS and "solutions" not in p.parts
                  and not p.name.startswith("test_"))


def available(path: Path) -> bool:
    """True if the interpreter, and any tool named in a '# requires: a b' first line, is installed."""
    tools = [NEEDS[path.suffix]] if path.suffix in NEEDS else []
    first = path.read_text(encoding="utf-8").splitlines()[:1]
    if first and first[0].startswith("# requires:"):
        tools += first[0].split(":", 1)[1].split()
    return all(shutil.which(t) is not None for t in tools)


def run(path: Path) -> str:
    env = {**os.environ, "PYTHONUTF8": "1", "PYTHONIOENCODING": "utf-8", "LC_ALL": "C.UTF-8"}
    result = subprocess.run(
        RUNNERS[path.suffix](path),
        cwd=path.parent,
        capture_output=True,
        env=env,
        timeout=60,
    )
    out = result.stdout.decode("utf-8").replace("\r\n", "\n")
    if result.returncode != 0:
        out += f"[exit {result.returncode}]\n" + result.stderr.decode("utf-8", "replace")
    return out


if __name__ == "__main__":
    # Regenerate golden files: python tools/listings.py [path-filter]
    flt = sys.argv[1] if len(sys.argv) > 1 else ""
    for p in listings():
        if flt in str(p) and available(p):
            out = run(p)
            p.with_suffix(".out").write_text(out, encoding="utf-8", newline="\n")
            print(f"== {p.relative_to(ROOT)}\n{out}")
