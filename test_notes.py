import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\thello world\t\n") == "hello world"


def test_add_note_returns_text_that_needs_no_stripping():
    assert add_note("hello") == "hello"


@pytest.mark.parametrize("text", ["", " ", " \n\t "])
def test_add_note_rejects_empty_text(text):
    with pytest.raises(ValueError):
        add_note(text)
