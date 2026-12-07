import json

import store


def test_missing_file_returns_empty_list(tmp_path):
    assert store.list_notes(tmp_path / "notes.json") == []


def test_add_note_appends_and_writes_json_list(tmp_path):
    path = tmp_path / "notes.json"
    store.add_note(path, "first")
    store.add_note(path, "second")

    assert json.loads(path.read_text(encoding="utf-8")) == ["first", "second"]
    assert store.list_notes(path) == ["first", "second"]


def test_notes_keep_quote_and_non_latin_text(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'She said "hello"'
    non_latin = "안녕하세요"

    store.add_note(path, quoted)
    store.add_note(path, non_latin)

    assert store.list_notes(path) == [quoted, non_latin]
