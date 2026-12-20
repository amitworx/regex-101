"""Every listing printed in the book must produce exactly the output shown in its .out file."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
from listings import ROOT, available, listings, run  # noqa: E402

ALL = listings()


@pytest.mark.parametrize("path", ALL, ids=[str(p.relative_to(ROOT / "chapters")) for p in ALL])
def test_listing_output(path: Path) -> None:
    if not available(path):
        pytest.skip(f"tool for {path.suffix} not installed")
    expected = path.with_suffix(".out")
    assert expected.exists(), f"missing golden file {expected.name}"
    assert run(path) == expected.read_text(encoding="utf-8")


SOLUTIONS = sorted((ROOT / "chapters").glob("*/solutions/*.py"))


@pytest.mark.parametrize("path", SOLUTIONS, ids=[p.parent.parent.name for p in SOLUTIONS])
def test_exercise_solutions(path: Path) -> None:
    """Solution files check themselves with assert statements and print 'All checks passed.'"""
    assert run(path).endswith("All checks passed.\n")


def test_listing_names_are_unique_per_folder() -> None:
    """Two listings in one folder must not share a stem, or they would share a .out file."""
    stems = [(p.parent, p.stem) for p in ALL]
    assert len(stems) == len(set(stems))
