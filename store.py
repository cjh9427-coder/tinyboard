"""Append-only JSON list of note strings."""

import json
from pathlib import Path


def list_notes(path):
    file = Path(path)
    if not file.is_file():
        return []
    return json.loads(file.read_text(encoding="utf-8"))


def add_note(path, text):
    notes = list_notes(path)
    notes.append(text)
    Path(path).write_text(
        json.dumps(notes, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
