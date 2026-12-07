import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\thello world \r") == "hello world"


def test_add_note_keeps_internal_whitespace():
    assert add_note("  hello   world  ") == "hello   world"


def test_add_note_returns_text_that_needs_no_stripping():
    assert add_note("hello") == "hello"


def test_add_note_rejects_empty_text():
    with pytest.raises(ValueError):
        add_note("")


def test_add_note_rejects_whitespace_only_text():
    with pytest.raises(ValueError):
        add_note(" \n\t\r ")
