import pytest

from notes import add_note


def test_add_note_strips_surrounding_whitespace():
    assert add_note("  hello  ") == "hello"
    assert add_note("\n\tnote\n") == "note"


def test_add_note_keeps_internal_whitespace():
    assert add_note("  hello world  ") == "hello world"


def test_add_note_returns_already_stripped_text():
    assert add_note("hello") == "hello"


@pytest.mark.parametrize("text", ["", "   ", "\n\t", " \n "])
def test_add_note_rejects_empty_text(text):
    with pytest.raises(ValueError):
        add_note(text)
