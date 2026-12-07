"""A JSON list of note strings stored at a filesystem path."""

import json
from pathlib import Path


def add_note(path, text):
    """Append text and write the notes as a JSON list at path."""
    notes = list_notes(path)
    notes.append(text)
    with Path(path).open("w", encoding="utf-8") as handle:
        json.dump(notes, handle, ensure_ascii=False)


def list_notes(path):
    """Return the notes at path, or an empty list when the file is missing."""
    file = Path(path)
    if not file.exists():
        return []
    with file.open(encoding="utf-8") as handle:
        return json.load(handle)
