import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    assert list_notes(tmp_path / "notes.json") == []


def test_add_note_appends_quote_and_non_latin(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'She said "go"'
    hangul = "한글 메모"

    add_note(path, quoted)
    add_note(path, hangul)

    assert list_notes(path) == [quoted, hangul]
    assert json.loads(path.read_text(encoding="utf-8")) == [quoted, hangul]
