"""Tests for the JSON note store."""

import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    missing = tmp_path / "notes.json"

    assert list_notes(missing) == []
    assert not missing.exists()


def test_add_note_appends_and_writes_json_list(tmp_path):
    path = tmp_path / "notes.json"

    add_note(path, "first")
    add_note(path, "second")

    written = json.loads(path.read_text(encoding="utf-8"))
    assert written == ["first", "second"]
    assert list_notes(path) == ["first", "second"]


def test_notes_keep_quote_and_non_latin_text(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'She said "save this"'
    hangul = "안녕하세요"

    add_note(str(path), quoted)
    add_note(str(path), hangul)

    assert list_notes(str(path)) == [quoted, hangul]
    assert json.loads(path.read_text(encoding="utf-8")) == [quoted, hangul]
