"""Property-based tests with Hypothesis: let the computer invent the test cases."""
import re
from datetime import date

from hypothesis import given
from hypothesis import strategies as st

from patterns import ISO_DATE


@given(st.dates())
def test_every_real_date_matches(d: date):
    """Any date Python can make, written in ISO format, must match."""
    assert ISO_DATE.fullmatch(d.isoformat())


@given(st.from_regex(ISO_DATE, fullmatch=True))
def test_every_match_has_sane_parts(text: str):
    """Hypothesis generates strings FROM the pattern; check what the pattern promises."""
    m = ISO_DATE.fullmatch(text)
    assert 1 <= int(m["month"]) <= 12
    assert 1 <= int(m["day"]) <= 31


@given(st.text())
def test_escape_always_matches_itself(s: str):
    """re.escape must make ANY text match itself literally."""
    assert re.fullmatch(re.escape(s), s)
