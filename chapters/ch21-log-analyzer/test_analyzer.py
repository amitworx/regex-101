"""Tests for the log pattern: run with `uv run pytest chapters/ch21-log-analyzer`."""
import pytest

from log_pattern import LINE


@pytest.mark.parametrize("line", [
    '1.2.3.4 - - [21/Dec/2026:09:15:02 +0000] "GET / HTTP/1.1" 200 5 "-" "x" 0.1',
    '1.2.3.4 - bob [21/Dec/2026:09:15:02 +0000] "DELETE /a/b HTTP/2.0" 204 - "-" "x"',
    '2001:db8::1 - - [21/Dec/2026:09:15:02 +0000] "GET /?q=1 HTTP/1.1" 200 5 "https://a/" "Moz (X)" 1.5',
])
def test_good_lines_parse(line):
    assert LINE.match(line)


@pytest.mark.parametrize("line", [
    "",
    "garbage",
    '1.2.3.4 - - [21/Dec/2026] "GET / HTTP/1.1" 2000 5 "-" "x"',      # 4-digit status
    '1.2.3.4 - - [21/Dec/2026] "GET / HTTP/1.1" 200 5 "-"',            # missing agent
])
def test_bad_lines_are_rejected(line):
    assert not LINE.match(line)


def test_fields():
    m = LINE.match('9.9.9.9 - ada [t] "POST /login HTTP/1.1" 302 0 "-" "curl" 0.150')
    assert (m["user"], m["method"], m["path"], m["status"], m["seconds"]) == ("ada", "POST", "/login", "302", "0.150")
