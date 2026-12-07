import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\tkeep inner  space\n") == "keep inner  space"


def test_add_note_returns_text_that_needs_no_stripping():
    assert add_note("hello") == "hello"


def test_add_note_rejects_empty_string():
    with pytest.raises(ValueError):
        add_note("")


def test_add_note_rejects_whitespace_only():
    with pytest.raises(ValueError):
        add_note(" \n\t ")
