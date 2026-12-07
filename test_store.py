"""Tests for the JSON note store."""

import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    missing = tmp_path / "notes.json"

    assert list_notes(missing) == []
    assert not missing.exists()


def test_add_note_appends_a_json_list(tmp_path):
    path = tmp_path / "notes.json"

    add_note(path, "first")
    add_note(path, "second")

    assert list_notes(path) == ["first", "second"]
    assert json.loads(path.read_text(encoding="utf-8")) == ["first", "second"]


def test_notes_keep_quotes_and_non_latin_text(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'she said "keep the quotes"'
    hangul = "안녕하세요"

    add_note(path, quoted)
    add_note(path, hangul)

    assert list_notes(path) == [quoted, hangul]
    stored = json.loads(path.read_text(encoding="utf-8"))
    assert stored == [quoted, hangul]
