import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    assert list_notes(tmp_path / "notes.json") == []


def test_add_note_appends_quote_and_non_latin(tmp_path):
    path = tmp_path / "notes.json"
    add_note(path, 'He said "hello"')
    add_note(path, "안녕하세요")

    assert list_notes(path) == ['He said "hello"', "안녕하세요"]
    assert json.loads(path.read_text(encoding="utf-8")) == [
        'He said "hello"',
        "안녕하세요",
    ]
