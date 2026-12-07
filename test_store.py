import json

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path):
    assert list_notes(tmp_path / "notes.json") == []


def test_add_note_appends_a_json_list(tmp_path):
    path = tmp_path / "notes.json"
    quoted = 'she said "hello"'
    hangul = "안녕하세요"

    add_note(path, quoted)
    add_note(path, hangul)

    stored = json.loads(path.read_text(encoding="utf-8"))
    assert stored == [quoted, hangul]
    assert list_notes(path) == [quoted, hangul]
