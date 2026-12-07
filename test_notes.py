import pytest

from notes import add_note


def test_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\tnote\n") == "note"


def test_keeps_internal_whitespace():
    assert add_note("  hello   world  ") == "hello   world"


def test_returns_stripped_text_unchanged_when_already_clean():
    assert add_note("hello") == "hello"


def test_empty_text_raises_value_error():
    with pytest.raises(ValueError):
        add_note("")


def test_whitespace_only_raises_value_error():
    with pytest.raises(ValueError):
        add_note("   \n\t  ")
