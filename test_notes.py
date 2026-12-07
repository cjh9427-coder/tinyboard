import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\tkeep inner  spaces\t\n") == "keep inner  spaces"


def test_add_note_returns_stripped_text():
    assert add_note("plain") == "plain"


def test_add_note_raises_value_error_when_stripped_text_is_empty():
    for text in ("", "   ", "\n\t \r"):
        with pytest.raises(ValueError):
            add_note(text)
