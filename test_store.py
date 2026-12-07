"""pytest coverage for the JSON note store."""

import json
from pathlib import Path

from store import add_note, list_notes


def test_missing_file_returns_empty_list(tmp_path: Path) -> None:
    missing = tmp_path / "missing.json"

    assert not missing.exists()
    assert list_notes(missing) == []
    assert list_notes(str(missing)) == []


def test_add_note_appends_quote_and_non_latin(tmp_path: Path) -> None:
    path = tmp_path / "notes.json"
    quoted = 'He said "hello"'
    hangul = "안녕하세요"

    add_note(path, quoted)
    add_note(str(path), hangul)

    assert list_notes(path) == [quoted, hangul]
    assert list_notes(str(path)) == [quoted, hangul]

    raw = path.read_text(encoding="utf-8")
    assert raw.startswith("[")
    assert json.loads(raw) == [quoted, hangul]
    assert hangul in raw
