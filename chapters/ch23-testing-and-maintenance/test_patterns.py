"""Example-based tests: the first line of defence for any pattern."""
import time

import pytest

from patterns import HEX_COLOUR, ISO_DATE, UK_POSTCODE


@pytest.mark.parametrize("text", ["SW1A 1AA", "M1 1AE", "EC1A1BB", "B33 8TH"])
def test_postcode_accepts(text):
    assert UK_POSTCODE.fullmatch(text)


@pytest.mark.parametrize("text", ["", "SW1A", "sw1a 1aa", "SW1A  1AA", "12345", "SW1A 1AA extra"])
def test_postcode_rejects(text):
    assert not UK_POSTCODE.fullmatch(text)


@pytest.mark.parametrize("text, expected", [
    ("2026-12-21", ("2026", "12", "21")),
    ("2000-01-01", ("2000", "01", "01")),
])
def test_date_groups(text, expected):
    assert ISO_DATE.fullmatch(text).groups() == expected


@pytest.mark.parametrize("text", ["2026-13-01", "2026-00-10", "2026-12-32", "26-12-21"])
def test_date_rejects(text):
    assert not ISO_DATE.fullmatch(text)


def test_hex_colour_is_fast_on_hostile_input():
    start = time.perf_counter()
    HEX_COLOUR.fullmatch("#" + "a" * 100_000 + "!")
    assert time.perf_counter() - start < 0.1
