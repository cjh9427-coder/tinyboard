import pytest

from notes import add_note


def test_add_note_returns_stripped_text():
    assert add_note("  hello  ") == "hello"


def test_add_note_keeps_internal_whitespace():
    assert add_note("\thello world\n") == "hello world"


def test_add_note_rejects_empty_text():
    with pytest.raises(ValueError):
        add_note("")


def test_add_note_rejects_whitespace_only_text():
    with pytest.raises(ValueError):
        add_note(" \n\t ")
