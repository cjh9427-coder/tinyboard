"""A JSON list of note strings at a caller-supplied path."""

import json
from pathlib import Path


def list_notes(path):
    file = Path(path)
    try:
        raw = file.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    return json.loads(raw)


def add_note(path, text):
    notes = list_notes(path)
    notes.append(text)
    Path(path).write_text(
        json.dumps(notes, ensure_ascii=False),
        encoding="utf-8",
    )
