import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    missing = tmp_path / "notes.json"
    assert list_notes(missing) == []
    assert not missing.exists()


def test_add_note_appends_quote_and_non_latin_notes(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'she said "hello"'
    hangul = "안녕하세요"
    add_note(path, quoted)
    add_note(path, hangul)
    assert list_notes(str(path)) == [quoted, hangul]
    assert json.loads(path.read_text(encoding="utf-8")) == [quoted, hangul]
