"""Tests for the JSON note store."""

import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    missing = tmp_path / "notes.json"
    assert list_notes(missing) == []


def test_add_note_appends_quote_and_non_latin_text(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'She said "hello"'
    hangul = "안녕하세요"

    add_note(path, quoted)
    add_note(str(path), hangul)

    assert list_notes(path) == [quoted, hangul]
    assert json.loads(path.read_text(encoding="utf-8")) == [quoted, hangul]
