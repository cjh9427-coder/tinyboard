import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace() -> None:
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\thello world \t") == "hello world"


def test_add_note_returns_text_without_extra_whitespace() -> None:
    assert add_note("hello") == "hello"


def test_add_note_raises_when_text_is_empty() -> None:
    with pytest.raises(ValueError):
        add_note("")


def test_add_note_raises_when_text_is_only_whitespace() -> None:
    with pytest.raises(ValueError):
        add_note(" \n\t ")
